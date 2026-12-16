// GPU port of comm222_phss and comm222_pp_hhss (2-body part), data resident on device.
// Straight port of the CPU algorithm: gather-based Pandya transforms + cuBLAS GEMMs per channel.
#include "g222.hh"
#include <cuda_runtime.h>
#include <cublas_v2.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>

#define CK(x) do{cudaError_t e=(x); if(e!=cudaSuccess){fprintf(stderr,"CUDA %s at %s:%d\n",cudaGetErrorString(e),__FILE__,__LINE__); exit(1);} }while(0)
#define CB(x) do{cublasStatus_t cb_st_=(x); if(cb_st_!=CUBLAS_STATUS_SUCCESS){fprintf(stderr,"cuBLAS %d at %s:%d\n",(int)cb_st_,__FILE__,__LINE__); exit(1);} }while(0)

struct DevT {
  int norb, D1, D2; long nkg; int hY, hZ;
  const int *j2,*l,*tz2; const double* occ;
  const int *chJ,*chN,*chKetOff; const long* chOff; const int *ketP,*ketQ; const double* w; const int* ketmapStd;
  const int *ccJ,*ccN,*ccNph,*ccKetOff,*ccPhOff; const long *ccZbarOff,*ccXbOff,*ccBOff;
  const int *ccKetP,*ccKetQ,*ccPhKets,*ketmapCC; const double* sixj;
};

__device__ __forceinline__ int ph(int x){ return (x&1) ? -1 : 1; }
__device__ __forceinline__ long idx2(int p,int q,int norb){ return (long)p*(2*norb-1-p)/2 + q; }
__device__ __forceinline__ double SIX(const DevT& t,int a,int b,int J,int c,int d,int J6){
  long i = ((((long)((a-1)/2)*t.D1 + (b-1)/2)*t.D2 + J)*t.D1 + (c-1)/2)*t.D1 + (d-1)/2;
  return t.sixj[i*t.D2 + J6];
}

// Forward Pandya of X and Y for one CC channel (cf. DoPandyaTransformation_SingleChannel_XandY).
// Xb: n x 2nph (col-major).  Bm: 2nph x 2n = [Ybar | Ybar_flip].
__global__ void k_pandya_fwd(DevT t, int ch, const double* __restrict__ X, const double* __restrict__ Y, double* Xb, double* Bm){
  const int n=t.ccN[ch], nph=t.ccNph[ch];
  const int iket = blockIdx.x*blockDim.x+threadIdx.x;
  const int col  = blockIdx.y*blockDim.y+threadIdx.y;
  if (iket>=n || col>=2*nph) return;
  const int Jcc=t.ccJ[ch];
  const int ibra = col % nph, ab_case = col / nph;
  const int phl = t.ccPhKets[t.ccPhOff[ch]+ibra];
  const int bp = t.ccKetP[t.ccKetOff[ch]+phl], bq = t.ccKetQ[t.ccKetOff[ch]+phl];
  const int a = ab_case==0? bp:bq, b = ab_case==0? bq:bp;
  const int c = t.ccKetP[t.ccKetOff[ch]+iket], d = t.ccKetQ[t.ccKetOff[ch]+iket];
  double Xbar=0, Ybar=0, nf=1.0;
  if (t.tz2[a]+t.tz2[d]-t.tz2[b]-t.tz2[c]==0) {
    const int ja=t.j2[a], jb=t.j2[b], jc=t.j2[c], jd=t.j2[d];
    if (a==d) nf*=M_SQRT2; if (c==b) nf*=M_SQRT2;
    int jmin = max(abs(ja-jd),abs(jc-jb))/2, jmax=min(ja+jd,jc+jb)/2, dJ=1;
    if (a==d || c==b){ dJ=2; jmin += jmin%2; }
    const int pb=(t.l[c]+t.l[b])%2, pk=(t.l[a]+t.l[d])%2;
    const int Tzb=(t.tz2[c]+t.tz2[b])/2, Tzk=(t.tz2[a]+t.tz2[d])/2;
    if (pb==pk && Tzb==Tzk) {
      const long kb = idx2(min(c,b),max(c,b),t.norb), kk = idx2(min(a,d),max(a,d),t.norb);
      for (int J=jmin; J<=jmax; J+=dJ){
        double s = SIX(t,ja,jb,Jcc,jc,jd,J);
        if (fabs(s)<1e-8) continue;
        int sc = 6*J + 2*(Tzb+1) + pb;
        int bi = t.ketmapStd[(long)sc*t.nkg+kb], ki = t.ketmapStd[(long)sc*t.nkg+kk];
        if (bi<0 || ki<0) continue;
        double p=1;
        if (c>b) p *= ph((jc+jb)/2+1+J);
        if (a>d) p *= ph((ja+jd)/2+1+J);
        long m = t.chOff[sc] + bi + (long)ki*t.chN[sc];
        Xbar -= (2*J+1)*s*p*X[m];
        Ybar -= (2*J+1)*s*p*Y[m]*t.hY;
      }
    }
  }
  double* xb = Xb + t.ccXbOff[ch]; double* bm = Bm + t.ccBOff[ch];
  xb[iket + (long)col*n] = Xbar*nf*(t.occ[a]-t.occ[b]);
  const int ld = 2*nph;
  bm[col + (long)iket*ld] = Ybar*nf;
  const int col2 = col<nph ? col+nph : col-nph;
  const int sph = ph((t.j2[bp]+t.j2[bq])/2), sk = ph((t.j2[c]+t.j2[d])/2);
  bm[col2 + (long)(n+iket)*ld] = Ybar*nf*sph*sk*t.hY;
}

// Zbar head: H += sZ H^T ; tail: T += T^T % PhaseMatZ.
__global__ void k_zbar_sym(DevT t, int ch, double* Zbar){
  const int n=t.ccN[ch];
  const int i = blockIdx.x*blockDim.x+threadIdx.x, k = blockIdx.y*blockDim.y+threadIdx.y;
  if (i>=n || k>=n || i>k) return;
  double* Zb = Zbar + t.ccZbarOff[ch];
  const double sZ = t.hZ;
  double hik=Zb[i+(long)k*n], hki=Zb[k+(long)i*n];
  if (i==k) Zb[i+(long)i*n] = hik + sZ*hik;
  else { Zb[i+(long)k*n] = hik + sZ*hki; Zb[k+(long)i*n] = hki + sZ*hik; }
  const int off=t.ccKetOff[ch];
  const double p = ph((t.j2[t.ccKetP[off+i]]+t.j2[t.ccKetQ[off+i]])/2) * ph((t.j2[t.ccKetP[off+k]]+t.j2[t.ccKetQ[off+k]])/2);
  double* T = Zb + (long)n*n;
  double tik=T[i+(long)k*n], tki=T[k+(long)i*n];
  if (i==k) T[i+(long)i*n] = tik + tik*p;
  else { T[i+(long)k*n] = tik + tki*p; T[k+(long)i*n] = tki + tik*p; }
}

// Inverse Pandya for one standard channel (cf. AddInversePandyaTransformation).
__global__ void k_inv_pandya(DevT t, int ch, const double* __restrict__ Zbar, double* Z){
  const int n=t.chN[ch];
  const int ibra = blockIdx.y*blockDim.y+threadIdx.y, iket = blockIdx.x*blockDim.x+threadIdx.x;
  const int ketmin = t.hZ>0 ? ibra : ibra+1;
  if (ibra>=n || iket>=n || iket<ketmin) return;
  const int J=t.chJ[ch], off=t.chKetOff[ch];
  const int i=t.ketP[off+ibra], j=t.ketQ[off+ibra], k=t.ketP[off+iket], l=t.ketQ[off+iket];
  const int jji=t.j2[i], jjj=t.j2[j], jjk=t.j2[k], jjl=t.j2[l];
  double commij=0, commji=0;
  {
    const int pcc=(t.l[i]+t.l[l])%2, tcc=abs(t.tz2[i]-t.tz2[l])/2;
    const int Jpmin=max(abs(jji-jjl),abs(jjk-jjj))/2, Jpmax=min(jji+jjl,jjk+jjj)/2;
    const long kil = idx2(min(i,l),max(i,l),t.norb), kkj = idx2(min(j,k),max(j,k),t.norb);
    for (int Jp=Jpmin; Jp<=Jpmax; ++Jp){
      double s = SIX(t,jji,jjj,J,jjk,jjl,Jp);
      if (fabs(s)<1e-8) continue;
      int cc = 6*Jp + 2*(tcc+1) + pcc; int nk=t.ccN[cc];
      int r = t.ketmapCC[(long)cc*t.nkg+kil] + (i>l?nk:0);
      int c = t.ketmapCC[(long)cc*t.nkg+kkj] + (k>j?nk:0);
      commij -= (2*Jp+1)*s*Zbar[t.ccZbarOff[cc] + r + (long)c*nk];
    }
  }
  if (k==l) commji = commij;
  else if (i==j) commji = ph((jji+jjj+jjk+jjl)/2)*commij;
  else {
    const int pcc=(t.l[i]+t.l[k])%2, tcc=abs(t.tz2[i]-t.tz2[k])/2;
    const int Jpmin=max(abs(jjj-jjl),abs(jjk-jji))/2, Jpmax=min(jjj+jjl,jjk+jji)/2;
    const long kik = idx2(min(i,k),max(i,k),t.norb), klj = idx2(min(l,j),max(l,j),t.norb);
    for (int Jp=Jpmin; Jp<=Jpmax; ++Jp){
      double s = SIX(t,jjj,jji,J,jjk,jjl,Jp);
      if (fabs(s)<1e-8) continue;
      int cc = 6*Jp + 2*(tcc+1) + pcc; int nk=t.ccN[cc];
      int r = t.ketmapCC[(long)cc*t.nkg+kik] + (i>k?nk:0);
      int c = t.ketmapCC[(long)cc*t.nkg+klj] + (l>j?nk:0);
      commji -= (2*Jp+1)*s*Zbar[t.ccZbarOff[cc] + r + (long)c*nk];
    }
  }
  const int dpb = (i==j), dpk=(k==l);
  const double norm = dpb==dpk ? 1.0+dpb : M_SQRT2;
  const double z = -(commij - ph((jjk+jjl)/2 - J)*commji)/norm;
  double* ZM = Z + t.chOff[ch];
  ZM[ibra + (long)iket*n] += z;
  if (ibra!=iket) ZM[iket + (long)ibra*n] += t.hZ*z;
}

__global__ void k_scale_rows(int n, const double* __restrict__ w, const double* __restrict__ Y, double* S){
  long e = (long)blockIdx.x*blockDim.x+threadIdx.x; if (e >= (long)n*n) return;
  S[e] = w[e % n]*Y[e];
}
__global__ void k_add_sym(int n, double sZ, const double* __restrict__ M, double* Z){
  const int i = blockIdx.x*blockDim.x+threadIdx.x, k = blockIdx.y*blockDim.y+threadIdx.y;
  if (i>=n || k>=n) return;
  Z[i+(long)k*n] += M[i+(long)k*n] + sZ*M[k+(long)i*n];
}

void g222_gpu_algebra(long n, int reps, double& tc, double& ta, double& ts, double& tn){
  double *a,*b; CK(cudaMalloc(&a,n*8)); CK(cudaMalloc(&b,n*8)); CK(cudaMemset(a,0,n*8)); CK(cudaMemset(b,0,n*8));
  cublasHandle_t h; CB(cublasCreate(&h));
  cudaEvent_t e0,e1; CK(cudaEventCreate(&e0)); CK(cudaEventCreate(&e1)); float ms;
  const double al=0.5; double nr=0; tc=ta=ts=tn=1e30;
  for (int r=0;r<=reps;r++){
    CK(cudaEventRecord(e0)); CK(cudaMemcpy(b,a,n*8,cudaMemcpyDeviceToDevice)); CK(cudaEventRecord(e1)); CK(cudaEventSynchronize(e1)); CK(cudaEventElapsedTime(&ms,e0,e1)); if(r) tc=std::min(tc,ms*1e-3);
    CK(cudaEventRecord(e0)); CB(cublasDaxpy(h,(int)std::min<long>(n,2147483647L),&al,a,1,b,1)); CK(cudaEventRecord(e1)); CK(cudaEventSynchronize(e1)); CK(cudaEventElapsedTime(&ms,e0,e1)); if(r) ta=std::min(ta,ms*1e-3);
    CK(cudaEventRecord(e0)); CB(cublasDscal(h,(int)std::min<long>(n,2147483647L),&al,b,1)); CK(cudaEventRecord(e1)); CK(cudaEventSynchronize(e1)); CK(cudaEventElapsedTime(&ms,e0,e1)); if(r) ts=std::min(ts,ms*1e-3);
    CK(cudaEventRecord(e0)); CB(cublasDnrm2(h,(int)std::min<long>(n,2147483647L),b,1,&nr)); CK(cudaEventRecord(e1)); CK(cudaEventSynchronize(e1)); CK(cudaEventElapsedTime(&ms,e0,e1)); if(r) tn=std::min(tn,ms*1e-3);
  }
  cublasDestroy(h); cudaFree(a); cudaFree(b);
}

template<class T> T* up(const std::vector<T>& v, double& bytes){
  T* p=nullptr; size_t b = std::max<size_t>(1,v.size())*sizeof(T); CK(cudaMalloc(&p,b));
  if(!v.empty()) CK(cudaMemcpy(p,v.data(),v.size()*sizeof(T),cudaMemcpyHostToDevice)); bytes+=b; return p;
}

void g222_gpu_run(const G222Tables& T, const double* X, const double* Y, double* Z, int reps, G222Timing& tm){
  double bytes=0;
  DevT d; d.norb=T.norb; d.D1=T.D1; d.D2=T.D2; d.nkg=T.nkg; d.hY=T.hY; d.hZ=T.hZ;
  d.j2=up(T.j2,bytes); d.l=up(T.l,bytes); d.tz2=up(T.tz2,bytes); d.occ=up(T.occ,bytes);
  d.chJ=up(T.chJ,bytes); d.chN=up(T.chN,bytes); d.chKetOff=up(T.chKetOff,bytes); d.chOff=up(T.chOff,bytes);
  d.ketP=up(T.ketP,bytes); d.ketQ=up(T.ketQ,bytes); d.w=up(T.w,bytes); d.ketmapStd=up(T.ketmapStd,bytes);
  d.ccJ=up(T.ccJ,bytes); d.ccN=up(T.ccN,bytes); d.ccNph=up(T.ccNph,bytes); d.ccKetOff=up(T.ccKetOff,bytes); d.ccPhOff=up(T.ccPhOff,bytes);
  d.ccZbarOff=up(T.ccZbarOff,bytes); d.ccXbOff=up(T.ccXbOff,bytes); d.ccBOff=up(T.ccBOff,bytes);
  d.ccKetP=up(T.ccKetP,bytes); d.ccKetQ=up(T.ccKetQ,bytes); d.ccPhKets=up(T.ccPhKets,bytes); d.ketmapCC=up(T.ketmapCC,bytes);
  d.sixj=up(T.sixj,bytes);
  const int NS=4;
  double *dX,*dY,*dZ,*dZbar,*dXb,*dB,*dS[NS],*dM[NS];
  size_t ob=T.opSize*sizeof(double);
  CK(cudaMalloc(&dX,ob)); CK(cudaMalloc(&dY,ob)); CK(cudaMalloc(&dZ,ob));
  CK(cudaMalloc(&dZbar,std::max<long>(1,T.zbarSize)*8)); CK(cudaMalloc(&dXb,std::max<long>(1,T.xbSize)*8)); CK(cudaMalloc(&dB,std::max<long>(1,T.bSize)*8));
  for(int s=0;s<NS;s++){ CK(cudaMalloc(&dS[s],(size_t)T.maxN*T.maxN*8)); CK(cudaMalloc(&dM[s],(size_t)T.maxN*T.maxN*8)); }
  bytes += 3.0*ob + 8.0*(T.zbarSize+T.xbSize+T.bSize) + 2.0*NS*8.0*T.maxN*T.maxN;
  tm.dev_mem_gb = bytes/1e9;
  cudaStream_t st[NS]; cublasHandle_t hb[NS];
  for(int s=0;s<NS;s++){ CK(cudaStreamCreate(&st[s])); CB(cublasCreate(&hb[s])); CB(cublasSetStream(hb[s],st[s])); }
  cudaEvent_t e0,e1; CK(cudaEventCreate(&e0)); CK(cudaEventCreate(&e1));
  auto tic=[&](){ CK(cudaDeviceSynchronize()); CK(cudaEventRecord(e0)); };
  auto toc=[&]()->double{ CK(cudaEventRecord(e1)); CK(cudaEventSynchronize(e1)); CK(cudaDeviceSynchronize()); float ms; CK(cudaEventElapsedTime(&ms,e0,e1)); return ms*1e-3; };

  tic(); CK(cudaMemcpy(dX,X,ob,cudaMemcpyHostToDevice)); CK(cudaMemcpy(dY,Y,ob,cudaMemcpyHostToDevice)); tm.h2d_xy = toc();

  const double one=1, zero=0;
  G222Timing acc; int counted=0;
  for (int rep=0; rep<=reps; rep++){
    G222Timing r;
    CK(cudaMemset(dZ,0,ob));
    // 1) forward Pandya
    tic();
    for (int ch=0; ch<T.nchcc; ch++){
      int n=T.ccN[ch], nph=T.ccNph[ch]; if (n==0||nph==0) continue;
      dim3 bl(32,8), gr((n+31)/32,(2*nph+7)/8);
      k_pandya_fwd<<<gr,bl,0,st[ch%NS]>>>(d,ch,dX,dY,dXb,dB);
    }
    r.pandya_fwd=toc();
    // 2) Zbar = Xb * B
    tic();
    for (int ch=0; ch<T.nchcc; ch++){
      int n=T.ccN[ch], nph=T.ccNph[ch]; if (n==0) continue;
      if (nph==0){ CK(cudaMemsetAsync(dZbar+T.ccZbarOff[ch],0,(size_t)2*n*n*8,st[ch%NS])); continue; }
      CB(cublasDgemm(hb[ch%NS],CUBLAS_OP_N,CUBLAS_OP_N,n,2*n,2*nph,&one,dXb+T.ccXbOff[ch],n,dB+T.ccBOff[ch],2*nph,&zero,dZbar+T.ccZbarOff[ch],n));
    }
    r.zbar_gemm=toc();
    // 3) symmetrize Zbar
    tic();
    for (int ch=0; ch<T.nchcc; ch++){
      int n=T.ccN[ch]; if (n==0||T.ccNph[ch]==0) continue;
      dim3 bl(16,16), gr((n+15)/16,(n+15)/16);
      k_zbar_sym<<<gr,bl,0,st[ch%NS]>>>(d,ch,dZbar);
    }
    r.zbar_sym=toc();
    // 4) inverse Pandya into Z
    tic();
    for (int ch=0; ch<T.nch; ch++){
      int n=T.chN[ch]; if (n==0) continue;
      dim3 bl(32,8), gr((n+31)/32,(n+7)/8);
      k_inv_pandya<<<gr,bl,0,st[ch%NS]>>>(d,ch,dZbar,dZ);
    }
    r.inv_pandya=toc();
    // 5) pp/hh ladder: Z += M + sZ M^T, M = X diag(w) Y   (same stream per channel keeps scratch safe)
    tic();
    for (int ch=0; ch<T.nch; ch++){
      int n=T.chN[ch]; if (n==0) continue; int s=ch%NS;
      long ne=(long)n*n;
      k_scale_rows<<<(ne+255)/256,256,0,st[s]>>>(n,d.w+T.chKetOff[ch],dY+T.chOff[ch],dS[s]);
      CB(cublasDgemm(hb[s],CUBLAS_OP_N,CUBLAS_OP_N,n,n,n,&one,dX+T.chOff[ch],n,dS[s],n,&zero,dM[s],n));
      dim3 bl(32,8), gr((n+31)/32,(n+7)/8);
      k_add_sym<<<gr,bl,0,st[s]>>>(n,(double)T.hZ,dM[s],dZ+T.chOff[ch]);
    }
    r.pphh=toc();
    r.total = r.pandya_fwd+r.zbar_gemm+r.zbar_sym+r.inv_pandya+r.pphh;
    fprintf(stdout,"gpu rep %d: fwd %.4f gemm %.4f sym %.4f inv %.4f pphh %.4f total %.4f s\n",rep,r.pandya_fwd,r.zbar_gemm,r.zbar_sym,r.inv_pandya,r.pphh,r.total);
    if (rep>0){ acc.pandya_fwd+=r.pandya_fwd; acc.zbar_gemm+=r.zbar_gemm; acc.zbar_sym+=r.zbar_sym; acc.inv_pandya+=r.inv_pandya; acc.pphh+=r.pphh; acc.total+=r.total; counted++; }
  }
  if (counted){ tm.pandya_fwd=acc.pandya_fwd/counted; tm.zbar_gemm=acc.zbar_gemm/counted; tm.zbar_sym=acc.zbar_sym/counted; tm.inv_pandya=acc.inv_pandya/counted; tm.pphh=acc.pphh/counted; tm.total=acc.total/counted; }
  tic(); CK(cudaMemcpy(Z,dZ,ob,cudaMemcpyDeviceToHost)); tm.d2h_z = toc();
  for(int s=0;s<NS;s++){ cublasDestroy(hb[s]); cudaStreamDestroy(st[s]); }
}
