// CUDA kernels for the GPU offload of comm222_pp_hh_221ss + comm222_phss (IMSRG_USE_GPU=ON only).
// Each kernel is a direct port of the corresponding CPU loop in Commutator.cc; see the comments there for the physics.
#include "CommutatorGPU_tables.hh"
#include <cuda_runtime.h>
#include <cublas_v2.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>

#define CK(x) do{cudaError_t e_=(x); if(e_!=cudaSuccess){fprintf(stderr,"CommutatorGPU: CUDA %s at %s:%d\n",cudaGetErrorString(e_),__FILE__,__LINE__); exit(1);} }while(0)
#define CB(x) do{cublasStatus_t s_=(x); if(s_!=CUBLAS_STATUS_SUCCESS){fprintf(stderr,"CommutatorGPU: cuBLAS %d at %s:%d\n",(int)s_,__FILE__,__LINE__); exit(1);} }while(0)

namespace cgpu {

struct DevT {
  int norb, D1, D2; long nkg; int hY, hZ;
  const int *j2,*l,*tz2; const double* occ;
  const int *chJ,*chN,*chKetOff; const long* chOff; const int *ketP,*ketQ; const double *wpp,*whh; const int* ketmapStd;
  const int *ccJ,*ccN,*ccNph,*ccKetOff,*ccPhOff; const long *ccZbarOff,*ccXbOff,*ccBOff;
  const int *ccKetP,*ccKetQ,*ccPhKets,*ketmapCC; const double* sixj;
  const int *obI,*obJ,*obcOff,*obcList;
};

__device__ __forceinline__ int ph(int x){ return (x&1) ? -1 : 1; }
__device__ __forceinline__ long idx2(int p,int q,int norb){ return (long)p*(2*norb-1-p)/2 + q; }
__device__ __forceinline__ double SIX(const DevT& t,int a,int b,int J,int c,int d,int J6){
  long i = ((((long)((a-1)/2)*t.D1 + (b-1)/2)*t.D2 + J)*t.D1 + (c-1)/2)*t.D1 + (d-1)/2;
  return t.sixj[i*t.D2 + J6];
}

// DoPandyaTransformation_SingleChannel_XandY + construction of [Ybar | Ybar_flip]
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

// Zbar head: H += hZ H^T ; tail: T += T^T % PhaseMatZ   (in place, one thread per pair i<=k)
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

// AddInversePandyaTransformation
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
// Mpp += hZ Mpp^T, Mhh += hZ Mhh^T (in place), Z += Mpp - Mhh
__global__ void k_pphh_sym_add(int n, double sZ, double* Mpp, double* Mhh, double* Z){
  const int i = blockIdx.x*blockDim.x+threadIdx.x, k = blockIdx.y*blockDim.y+threadIdx.y;
  if (i>=n || k>=n || i>k) return;
  long ik=i+(long)k*n, ki=k+(long)i*n;
  if (i==k){ double p=Mpp[ik]*(1+sZ), h=Mhh[ik]*(1+sZ); Mpp[ik]=p; Mhh[ik]=h; Z[ik]+=p-h; return; }
  double pik=Mpp[ik], pki=Mpp[ki], hik=Mhh[ik], hki=Mhh[ki];
  double p1=pik+sZ*pki, p2=pki+sZ*pik, h1=hik+sZ*hki, h2=hki+sZ*hik;
  Mpp[ik]=p1; Mpp[ki]=p2; Mhh[ik]=h1; Mhh[ki]=h2;
  Z[ik] += p1-h1; Z[ki] += p2-h2;
}

__device__ __forceinline__ double tbme_J(const DevT& t, const double* M, int J, int a, int b, int c, int d){
  // TwoBodyME::GetTBME_J (unnormalized) for a scalar operator, bra (a,b), ket (c,d) in the same channel
  const int par=(t.l[a]+t.l[b])%2, Tz=(t.tz2[a]+t.tz2[b])/2;
  const int ch = 6*J + 2*(Tz+1) + par;
  const int bi = t.ketmapStd[(long)ch*t.nkg + idx2(min(a,b),max(a,b),t.norb)];
  const int ki = t.ketmapStd[(long)ch*t.nkg + idx2(min(c,d),max(c,d),t.norb)];
  if (bi<0 || ki<0) return 0.0;
  double p = 1.0;
  if (a==b) p*=M_SQRT2; if (c==d) p*=M_SQRT2;
  if (a>b) p *= ph((t.j2[a]+t.j2[b])/2+1+J);
  if (c>d) p *= ph((t.j2[c]+t.j2[d])/2+1+J);
  return p*M[t.chOff[ch] + bi + (long)ki*t.chN[ch]];
}

// one-body part of comm222_pp_hh_221ss
__global__ void k_221(DevT t, int npairs, const double* __restrict__ Mpp, const double* __restrict__ Mhh, double* Z1){
  const int ip = blockIdx.x*blockDim.x+threadIdx.x; if (ip>=npairs) return;
  const int i=t.obI[ip], j=t.obJ[ip];
  double zij=0;
  for (int c=0;c<t.norb;c++){
    const double nc=t.occ[c], nbarc=1.0-nc;
    const int Jmin = max(abs(t.j2[c]-t.j2[i]), abs(t.j2[c]-t.j2[j]))/2;
    const int Jmax = (t.j2[c] + min(t.j2[i],t.j2[j]))/2;
    if (fabs(nc)>1e-9)    for (int J=Jmin;J<=Jmax;J++) zij += (2*J+1)*nc   *tbme_J(t,Mpp,J,c,i,c,j);
    if (fabs(nbarc)>1e-9) for (int J=Jmin;J<=Jmax;J++) zij += (2*J+1)*nbarc*tbme_J(t,Mhh,J,c,i,c,j);
  }
  const double v = zij/(t.j2[i]+1.0);
  Z1[i + (long)j*t.norb] += v;
  if (i!=j) Z1[j + (long)i*t.norb] += t.hZ*v;
}

// comm122ss: W2(:,ij) = sum_a [Y2(:,aj) X1(a,i) - X2(:,aj) Y1(a,i)] f_ia + sum_a [Y2(:,ai) X1(a,j) - X2(:,ai) Y1(a,j)] f_ja
__global__ void k_122_w(DevT t, int ch, const double* __restrict__ X, const double* __restrict__ Y,
                        const double* __restrict__ X1, const double* __restrict__ Y1, double* W){
  const int n=t.chN[ch];
  const int r = blockIdx.x*blockDim.x+threadIdx.x, cij = blockIdx.y*blockDim.y+threadIdx.y;
  if (r>=n || cij>=n) return;
  const int J=t.chJ[ch], off=t.chKetOff[ch];
  const int i=t.ketP[off+cij], j=t.ketQ[off+cij];
  const double flip = -(double)ph((t.j2[i]+t.j2[j])/2 - J);
  const double* X2=X+t.chOff[ch]; const double* Y2=Y+t.chOff[ch];
  const long base=(long)ch*t.nkg; const int N=t.norb;
  double w=0;
  for (int q=t.obcOff[i]; q<t.obcOff[i+1]; q++){
    const int a=t.obcList[q];
    const int k = t.ketmapStd[base + idx2(min(a,j),max(a,j),N)]; if (k<0) continue;
    double f = a>j ? flip : (a==j ? M_SQRT2 : 1.0); if (i==j) f*=M_SQRT1_2;
    w += (Y2[r+(long)k*n]*X1[a+(long)i*N] - X2[r+(long)k*n]*Y1[a+(long)i*N])*f;
  }
  if (i!=j) for (int q=t.obcOff[j]; q<t.obcOff[j+1]; q++){
    const int a=t.obcList[q];
    const int k = t.ketmapStd[base + idx2(min(a,i),max(a,i),N)]; if (k<0) continue;
    double f = i>a ? flip : (i==a ? M_SQRT2 : 1.0);
    w += (Y2[r+(long)k*n]*X1[a+(long)j*N] - X2[r+(long)k*n]*Y1[a+(long)j*N])*f;
  }
  if (i==j) w*=2;
  W[r+(long)cij*n] = w;
}
__global__ void k_122_add(int n, double hZ, const double* __restrict__ W, double* Z){
  const int i = blockIdx.x*blockDim.x+threadIdx.x, k = blockIdx.y*blockDim.y+threadIdx.y;
  if (i>=n || k>=n) return;
  Z[i+(long)k*n] -= W[i+(long)k*n] + hZ*W[k+(long)i*n];
}

// ---------------------------------------------------------------- context
static const int NS=4;
struct Ctx {
  bool ok=false; DevT d; Tables T;
  double *dX=0,*dY=0,*dZ=0,*dPool=0,*dXb=0,*dB=0,*dZ1=0,*dX1=0,*dY1=0,*dS[NS]={0},*dS2[NS]={0};
  double *hX=0,*hY=0,*hZ=0,*hZ1=0,*hX1=0,*hY1=0;
  std::vector<void*> tabs;
  cudaStream_t st[NS]; cublasHandle_t hb[NS];
};
static Ctx C;

template<class V> static auto up(const V& v) -> decltype(&v[0]) {
  using E = typename V::value_type; E* p=nullptr; size_t b=std::max<size_t>(1,v.size())*sizeof(E);
  CK(cudaMalloc(&p,b)); if(!v.empty()) CK(cudaMemcpy(p,v.data(),v.size()*sizeof(E),cudaMemcpyHostToDevice)); C.tabs.push_back(p); return p;
}

void Release(){
  if (!C.ok) return;
  for (auto p: C.tabs) cudaFree(p); C.tabs.clear();
  cudaFree(C.dX); cudaFree(C.dY); cudaFree(C.dZ); cudaFree(C.dPool); cudaFree(C.dXb); cudaFree(C.dB); cudaFree(C.dZ1); cudaFree(C.dX1); cudaFree(C.dY1);
  for(int s=0;s<NS;s++){ cudaFree(C.dS[s]); cudaFree(C.dS2[s]); cublasDestroy(C.hb[s]); cudaStreamDestroy(C.st[s]); }
  cudaFreeHost(C.hX); cudaFreeHost(C.hY); cudaFreeHost(C.hZ); cudaFreeHost(C.hZ1); cudaFreeHost(C.hX1); cudaFreeHost(C.hY1);
  C = Ctx();
}

bool Setup(const Tables& T){
  Release();
  int ndev=0; if (cudaGetDeviceCount(&ndev)!=cudaSuccess || ndev<1) { cudaGetLastError(); return false; }
  size_t freeb=0,totb=0; CK(cudaMemGetInfo(&freeb,&totb));
  const double ob = 8.0*T.opSize;
  const double pool = std::max(8.0*T.zbarSize, 2*ob);
  const double need = 3*ob + pool + 8.0*(T.xbSize+T.bSize) + 2.0*NS*8.0*T.maxN*T.maxN + 8.0*T.sixj.size() + 4.0*(T.ketmapStd.size()+T.ketmapCC.size()) + (1<<28);
  fprintf(stdout,"CommutatorGPU: device memory needed %.2f GB, free %.2f GB\n",need/1e9,freeb/1e9); fflush(stdout);
  if (need > 0.95*freeb) return false;
  C.T = T; DevT& d=C.d;
  d.norb=T.norb; d.D1=T.D1; d.D2=T.D2; d.nkg=T.nkg;
  d.j2=up(T.j2); d.l=up(T.l); d.tz2=up(T.tz2); d.occ=up(T.occ);
  d.chJ=up(T.chJ); d.chN=up(T.chN); d.chKetOff=up(T.chKetOff); d.chOff=up(T.chOff);
  d.ketP=up(T.ketP); d.ketQ=up(T.ketQ); d.wpp=up(T.wpp); d.whh=up(T.whh); d.ketmapStd=up(T.ketmapStd);
  d.ccJ=up(T.ccJ); d.ccN=up(T.ccN); d.ccNph=up(T.ccNph); d.ccKetOff=up(T.ccKetOff); d.ccPhOff=up(T.ccPhOff);
  d.ccZbarOff=up(T.ccZbarOff); d.ccXbOff=up(T.ccXbOff); d.ccBOff=up(T.ccBOff);
  d.ccKetP=up(T.ccKetP); d.ccKetQ=up(T.ccKetQ); d.ccPhKets=up(T.ccPhKets); d.ketmapCC=up(T.ketmapCC);
  d.sixj=up(T.sixj); d.obI=up(T.obI); d.obJ=up(T.obJ); d.obcOff=up(T.obcOff); d.obcList=up(T.obcList);
  size_t obs=(size_t)T.opSize*8;
  CK(cudaMalloc(&C.dX,obs)); CK(cudaMalloc(&C.dY,obs)); CK(cudaMalloc(&C.dZ,obs));
  CK(cudaMalloc(&C.dPool,(size_t)pool)); CK(cudaMalloc(&C.dXb,std::max<long>(1,T.xbSize)*8)); CK(cudaMalloc(&C.dB,std::max<long>(1,T.bSize)*8));
  CK(cudaMalloc(&C.dZ1,(size_t)T.norb*T.norb*8)); CK(cudaMalloc(&C.dX1,(size_t)T.norb*T.norb*8)); CK(cudaMalloc(&C.dY1,(size_t)T.norb*T.norb*8));
  for(int s=0;s<NS;s++){ CK(cudaMalloc(&C.dS[s],(size_t)T.maxN*T.maxN*8)); CK(cudaMalloc(&C.dS2[s],(size_t)T.maxN*T.maxN*8));
    CK(cudaStreamCreate(&C.st[s])); CB(cublasCreate(&C.hb[s])); CB(cublasSetStream(C.hb[s],C.st[s])); }
  CK(cudaMallocHost(&C.hX,obs)); CK(cudaMallocHost(&C.hY,obs)); CK(cudaMallocHost(&C.hZ,obs)); CK(cudaMallocHost(&C.hZ1,(size_t)T.norb*T.norb*8));
  CK(cudaMallocHost(&C.hX1,(size_t)T.norb*T.norb*8)); CK(cudaMallocHost(&C.hY1,(size_t)T.norb*T.norb*8));
  C.ok=true;
  return true;
}

double* StageX(){return C.hX;} double* StageY(){return C.hY;} double* StageZ(){return C.hZ;} double* StageZ1(){return C.hZ1;}
double* StageX1(){return C.hX1;} double* StageY1(){return C.hY1;}

static double now_s(){ timespec ts; clock_gettime(CLOCK_MONOTONIC,&ts); return ts.tv_sec + 1e-9*ts.tv_nsec; }

void Run(int hX, int hY, int hZ, bool with122, Times& tm){
  (void)hX;
  const Tables& T=C.T; DevT d=C.d; d.hY=hY; d.hZ=hZ;
  const size_t obs=(size_t)T.opSize*8;
  double t0=now_s();
  CK(cudaMemcpyAsync(C.dX,C.hX,obs,cudaMemcpyHostToDevice,C.st[0]));
  CK(cudaMemcpyAsync(C.dY,C.hY,obs,cudaMemcpyHostToDevice,C.st[0]));
  CK(cudaMemsetAsync(C.dZ,0,obs,C.st[0])); CK(cudaMemsetAsync(C.dZ1,0,(size_t)T.norb*T.norb*8,C.st[0]));
  if (with122){ CK(cudaMemcpyAsync(C.dX1,C.hX1,(size_t)T.norb*T.norb*8,cudaMemcpyHostToDevice,C.st[0]));
                CK(cudaMemcpyAsync(C.dY1,C.hY1,(size_t)T.norb*T.norb*8,cudaMemcpyHostToDevice,C.st[0])); }
  CK(cudaStreamSynchronize(C.st[0]));
  double t1=now_s();
  const double one=1, zero=0;
  double* dZbar=C.dPool;
  for (int ch=0; ch<T.nchcc; ch++){
    int n=T.ccN[ch], nph=T.ccNph[ch]; if (n==0||nph==0) continue;
    dim3 bl(32,8), gr((n+31)/32,(2*nph+7)/8);
    k_pandya_fwd<<<gr,bl,0,C.st[ch%NS]>>>(d,ch,C.dX,C.dY,C.dXb,C.dB);
  }
  for (int ch=0; ch<T.nchcc; ch++){
    int n=T.ccN[ch], nph=T.ccNph[ch]; if (n==0) continue;
    if (nph==0){ CK(cudaMemsetAsync(dZbar+T.ccZbarOff[ch],0,(size_t)2*n*n*8,C.st[ch%NS])); continue; }
    CB(cublasDgemm(C.hb[ch%NS],CUBLAS_OP_N,CUBLAS_OP_N,n,2*n,2*nph,&one,C.dXb+T.ccXbOff[ch],n,C.dB+T.ccBOff[ch],2*nph,&zero,dZbar+T.ccZbarOff[ch],n));
    dim3 bl(16,16), gr((n+15)/16,(n+15)/16);
    k_zbar_sym<<<gr,bl,0,C.st[ch%NS]>>>(d,ch,dZbar);
  }
  CK(cudaDeviceSynchronize());   // inverse transform reads all CC channels
  for (int ch=0; ch<T.nch; ch++){
    int n=T.chN[ch]; if (n==0) continue;
    dim3 bl(32,8), gr((n+31)/32,(n+7)/8);
    k_inv_pandya<<<gr,bl,0,C.st[ch%NS]>>>(d,ch,dZbar,C.dZ);
  }
  CK(cudaDeviceSynchronize());   // pool is reused for Mpp/Mhh below
  double* dMpp=C.dPool; double* dMhh=C.dPool+T.opSize;
  for (int ch=0; ch<T.nch; ch++){
    int n=T.chN[ch]; if (n==0) continue; int s=ch%NS; long ne=(long)n*n;
    k_scale_rows<<<(ne+255)/256,256,0,C.st[s]>>>(n,d.wpp+T.chKetOff[ch],C.dY+T.chOff[ch],C.dS[s]);
    CB(cublasDgemm(C.hb[s],CUBLAS_OP_N,CUBLAS_OP_N,n,n,n,&one,C.dX+T.chOff[ch],n,C.dS[s],n,&zero,dMpp+T.chOff[ch],n));
    k_scale_rows<<<(ne+255)/256,256,0,C.st[s]>>>(n,d.whh+T.chKetOff[ch],C.dY+T.chOff[ch],C.dS2[s]);
    CB(cublasDgemm(C.hb[s],CUBLAS_OP_N,CUBLAS_OP_N,n,n,n,&one,C.dX+T.chOff[ch],n,C.dS2[s],n,&zero,dMhh+T.chOff[ch],n));
    dim3 bl(16,16), gr((n+15)/16,(n+15)/16);
    k_pphh_sym_add<<<gr,bl,0,C.st[s]>>>(n,(double)hZ,dMpp+T.chOff[ch],dMhh+T.chOff[ch],C.dZ+T.chOff[ch]);
  }
  if (with122){
    for (int ch=0; ch<T.nch; ch++){
      int n=T.chN[ch]; if (n==0) continue; int s=ch%NS;
      dim3 bl(32,8), gr((n+31)/32,(n+7)/8);
      k_122_w<<<gr,bl,0,C.st[s]>>>(d,ch,C.dX,C.dY,C.dX1,C.dY1,C.dS[s]);
      k_122_add<<<gr,bl,0,C.st[s]>>>(n,(double)hZ,C.dS[s],C.dZ+T.chOff[ch]);
    }
  }
  CK(cudaDeviceSynchronize());
  int np=T.obI.size();
  if (np>0) k_221<<<(np+127)/128,128,0,C.st[0]>>>(d,np,dMpp,dMhh,C.dZ1);
  CK(cudaDeviceSynchronize());
  double t2=now_s();
  CK(cudaMemcpyAsync(C.hZ,C.dZ,obs,cudaMemcpyDeviceToHost,C.st[0]));
  CK(cudaMemcpyAsync(C.hZ1,C.dZ1,(size_t)T.norb*T.norb*8,cudaMemcpyDeviceToHost,C.st[0]));
  CK(cudaStreamSynchronize(C.st[0]));
  double t3=now_s();
  tm.h2d=t1-t0; tm.kernels=t2-t1; tm.d2h=t3-t2;
}

} // namespace cgpu
