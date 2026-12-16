// CPU (OpenMP + libsci dgemm) version of the g222 GPU algorithm: same flat layout and index tables.
// Separates "better data layout / no index lookups" from "GPU hardware" in the kernel speedup.
#include "g222.hh"
#include <omp.h>
#include <cmath>
#include <cstring>
#include <algorithm>
#include <cstdio>

extern "C" void dgemm_(const char*,const char*,const int*,const int*,const int*,const double*,const double*,const int*,const double*,const int*,const double*,double*,const int*);

static inline int ph(int x){ return (x&1) ? -1 : 1; }
static inline long idx2(int p,int q,int norb){ return (long)p*(2*norb-1-p)/2 + q; }
static inline double SIX(const G222Tables& t,int a,int b,int J,int c,int d,int J6){
  long i = ((((long)((a-1)/2)*t.D1 + (b-1)/2)*t.D2 + J)*t.D1 + (c-1)/2)*t.D1 + (d-1)/2;
  return t.sixj[i*t.D2 + J6];
}
static void gemm(int m,int n,int k,const double* A,int lda,const double* B,int ldb,double* C,int ldc){
  const double one=1, zero=0; dgemm_("N","N",&m,&n,&k,&one,A,&lda,B,&ldb,&zero,C,&ldc);
}

void g222_cpuflat_run(const G222Tables& t, const double* X, const double* Y, double* Z, int reps, G222Timing& tm){
  std::vector<double> Zbar(t.zbarSize), Xb(t.xbSize), Bm(t.bSize);
  std::vector<double> S((size_t)t.maxN*t.maxN), M((size_t)t.maxN*t.maxN);
  G222Timing acc; int counted=0;
  for (int rep=0; rep<=reps; rep++){
    G222Timing r;
    std::memset(Z,0,t.opSize*8);
    double a0=omp_get_wtime();
    // forward Pandya: one task per (cc channel, iket)
    #pragma omp parallel for schedule(dynamic,1)
    for (int ch=0; ch<t.nchcc; ch++){
      const int n=t.ccN[ch], nph=t.ccNph[ch]; if (!n || !nph) continue;
      const int Jcc=t.ccJ[ch], ld=2*nph;
      double* xb=&Xb[t.ccXbOff[ch]]; double* bm=&Bm[t.ccBOff[ch]];
      for (int col=0; col<2*nph; col++){
        const int ibra=col%nph, ab=col/nph, phl=t.ccPhKets[t.ccPhOff[ch]+ibra];
        const int bp=t.ccKetP[t.ccKetOff[ch]+phl], bq=t.ccKetQ[t.ccKetOff[ch]+phl];
        const int a= ab==0?bp:bq, b= ab==0?bq:bp;
        const int sph = ph((t.j2[bp]+t.j2[bq])/2);
        const int col2 = col<nph? col+nph : col-nph;
        for (int iket=0; iket<n; iket++){
          const int c=t.ccKetP[t.ccKetOff[ch]+iket], d=t.ccKetQ[t.ccKetOff[ch]+iket];
          double Xbar=0,Ybar=0,nf=1.0;
          if (t.tz2[a]+t.tz2[d]-t.tz2[b]-t.tz2[c]==0){
            const int ja=t.j2[a], jb=t.j2[b], jc=t.j2[c], jd=t.j2[d];
            if (a==d) nf*=M_SQRT2; if (c==b) nf*=M_SQRT2;
            int jmin=std::max(std::abs(ja-jd),std::abs(jc-jb))/2, jmax=std::min(ja+jd,jc+jb)/2, dJ=1;
            if (a==d || c==b){ dJ=2; jmin+=jmin%2; }
            const int pb=(t.l[c]+t.l[b])%2, pk=(t.l[a]+t.l[d])%2, Tzb=(t.tz2[c]+t.tz2[b])/2, Tzk=(t.tz2[a]+t.tz2[d])/2;
            if (pb==pk && Tzb==Tzk){
              const long kb=idx2(std::min(c,b),std::max(c,b),t.norb), kk=idx2(std::min(a,d),std::max(a,d),t.norb);
              for (int J=jmin; J<=jmax; J+=dJ){
                double s=SIX(t,ja,jb,Jcc,jc,jd,J); if (std::fabs(s)<1e-8) continue;
                int sc=6*J+2*(Tzb+1)+pb; int bi=t.ketmapStd[(long)sc*t.nkg+kb], ki=t.ketmapStd[(long)sc*t.nkg+kk];
                if (bi<0||ki<0) continue;
                double p=1; if (c>b) p*=ph((jc+jb)/2+1+J); if (a>d) p*=ph((ja+jd)/2+1+J);
                long m=t.chOff[sc]+bi+(long)ki*t.chN[sc];
                Xbar -= (2*J+1)*s*p*X[m]; Ybar -= (2*J+1)*s*p*Y[m]*t.hY;
              }
            }
          }
          xb[iket+(long)col*n] = Xbar*nf*(t.occ[a]-t.occ[b]);
          bm[col+(long)iket*ld] = Ybar*nf;
          bm[col2+(long)(n+iket)*ld] = Ybar*nf*sph*ph((t.j2[c]+t.j2[d])/2)*t.hY;
        }
      }
    }
    double a1=omp_get_wtime();
    // Zbar GEMMs: threaded BLAS, channels in sequence
    for (int ch=0; ch<t.nchcc; ch++){
      const int n=t.ccN[ch], nph=t.ccNph[ch]; if (!n) continue;
      if (!nph){ std::memset(&Zbar[t.ccZbarOff[ch]],0,(size_t)2*n*n*8); continue; }
      gemm(n,2*n,2*nph,&Xb[t.ccXbOff[ch]],n,&Bm[t.ccBOff[ch]],2*nph,&Zbar[t.ccZbarOff[ch]],n);
    }
    double a2=omp_get_wtime();
    #pragma omp parallel for schedule(dynamic,1)
    for (int ch=0; ch<t.nchcc; ch++){
      const int n=t.ccN[ch]; if (!n || !t.ccNph[ch]) continue;
      double* Zb=&Zbar[t.ccZbarOff[ch]]; double* T=Zb+(long)n*n; const int off=t.ccKetOff[ch]; const double sZ=t.hZ;
      for (int k=0;k<n;k++){ const int sk=ph((t.j2[t.ccKetP[off+k]]+t.j2[t.ccKetQ[off+k]])/2);
        for (int i=0;i<=k;i++){
          double hik=Zb[i+(long)k*n], hki=Zb[k+(long)i*n];
          if (i==k) Zb[i+(long)i*n]=hik+sZ*hik; else { Zb[i+(long)k*n]=hik+sZ*hki; Zb[k+(long)i*n]=hki+sZ*hik; }
          const double p = ph((t.j2[t.ccKetP[off+i]]+t.j2[t.ccKetQ[off+i]])/2)*sk;
          double tik=T[i+(long)k*n], tki=T[k+(long)i*n];
          if (i==k) T[i+(long)i*n]=tik+tik*p; else { T[i+(long)k*n]=tik+tki*p; T[k+(long)i*n]=tki+tik*p; }
        }}
    }
    double a3=omp_get_wtime();
    // inverse Pandya: one task per (channel, bra) row
    std::vector<std::pair<int,int>> rows; for (int ch=0; ch<t.nch; ch++) for (int ib=0; ib<t.chN[ch]; ib++) rows.push_back({ch,ib});
    #pragma omp parallel for schedule(dynamic,8)
    for (long rr=0; rr<(long)rows.size(); rr++){
      const int ch=rows[rr].first, ibra=rows[rr].second, n=t.chN[ch], J=t.chJ[ch], off=t.chKetOff[ch];
      const int i=t.ketP[off+ibra], j=t.ketQ[off+ibra]; const int jji=t.j2[i], jjj=t.j2[j];
      double* ZM=Z+t.chOff[ch];
      for (int iket=(t.hZ>0?ibra:ibra+1); iket<n; iket++){
        const int k=t.ketP[off+iket], l=t.ketQ[off+iket]; const int jjk=t.j2[k], jjl=t.j2[l];
        double commij=0, commji=0;
        { const int pcc=(t.l[i]+t.l[l])%2, tcc=std::abs(t.tz2[i]-t.tz2[l])/2;
          const int Jpmin=std::max(std::abs(jji-jjl),std::abs(jjk-jjj))/2, Jpmax=std::min(jji+jjl,jjk+jjj)/2;
          const long kil=idx2(std::min(i,l),std::max(i,l),t.norb), kkj=idx2(std::min(j,k),std::max(j,k),t.norb);
          for (int Jp=Jpmin; Jp<=Jpmax; ++Jp){ double s=SIX(t,jji,jjj,J,jjk,jjl,Jp); if (std::fabs(s)<1e-8) continue;
            int cc=6*Jp+2*(tcc+1)+pcc; int nk=t.ccN[cc];
            int r=t.ketmapCC[(long)cc*t.nkg+kil]+(i>l?nk:0), c=t.ketmapCC[(long)cc*t.nkg+kkj]+(k>j?nk:0);
            commij -= (2*Jp+1)*s*Zbar[t.ccZbarOff[cc]+r+(long)c*nk]; } }
        if (k==l) commji=commij;
        else if (i==j) commji=ph((jji+jjj+jjk+jjl)/2)*commij;
        else { const int pcc=(t.l[i]+t.l[k])%2, tcc=std::abs(t.tz2[i]-t.tz2[k])/2;
          const int Jpmin=std::max(std::abs(jjj-jjl),std::abs(jjk-jji))/2, Jpmax=std::min(jjj+jjl,jjk+jji)/2;
          const long kik=idx2(std::min(i,k),std::max(i,k),t.norb), klj=idx2(std::min(l,j),std::max(l,j),t.norb);
          for (int Jp=Jpmin; Jp<=Jpmax; ++Jp){ double s=SIX(t,jjj,jji,J,jjk,jjl,Jp); if (std::fabs(s)<1e-8) continue;
            int cc=6*Jp+2*(tcc+1)+pcc; int nk=t.ccN[cc];
            int r=t.ketmapCC[(long)cc*t.nkg+kik]+(i>k?nk:0), c=t.ketmapCC[(long)cc*t.nkg+klj]+(l>j?nk:0);
            commji -= (2*Jp+1)*s*Zbar[t.ccZbarOff[cc]+r+(long)c*nk]; } }
        const int dpb=(i==j), dpk=(k==l); const double norm = dpb==dpk ? 1.0+dpb : M_SQRT2;
        const double z = -(commij - ph((jjk+jjl)/2-J)*commji)/norm;
        ZM[ibra+(long)iket*n] += z; if (ibra!=iket) ZM[iket+(long)ibra*n] += t.hZ*z;
      }
    }
    double a4=omp_get_wtime();
    // pp/hh: threaded BLAS per channel
    for (int ch=0; ch<t.nch; ch++){
      const int n=t.chN[ch]; if (!n) continue; const long ne=(long)n*n;
      const double* w=&t.w[t.chKetOff[ch]]; const double* Yc=Y+t.chOff[ch];
      #pragma omp parallel for
      for (long e=0;e<ne;e++) S[e]=w[e%n]*Yc[e];
      gemm(n,n,n,X+t.chOff[ch],n,S.data(),n,M.data(),n);
      double* Zc=Z+t.chOff[ch]; const double sZ=t.hZ;
      #pragma omp parallel for
      for (int k=0;k<n;k++) for (int i=0;i<n;i++) Zc[i+(long)k*n] += M[i+(long)k*n] + sZ*M[k+(long)i*n];
    }
    double a5=omp_get_wtime();
    r.pandya_fwd=a1-a0; r.zbar_gemm=a2-a1; r.zbar_sym=a3-a2; r.inv_pandya=a4-a3; r.pphh=a5-a4; r.total=a5-a0;
    printf("cpuflat rep %d: fwd %.4f gemm %.4f sym %.4f inv %.4f pphh %.4f total %.4f s\n",rep,r.pandya_fwd,r.zbar_gemm,r.zbar_sym,r.inv_pandya,r.pphh,r.total); fflush(stdout);
    if (rep>0){ acc.pandya_fwd+=r.pandya_fwd; acc.zbar_gemm+=r.zbar_gemm; acc.zbar_sym+=r.zbar_sym; acc.inv_pandya+=r.inv_pandya; acc.pphh+=r.pphh; acc.total+=r.total; counted++; }
  }
  if (counted){ tm.pandya_fwd=acc.pandya_fwd/counted; tm.zbar_gemm=acc.zbar_gemm/counted; tm.zbar_sym=acc.zbar_sym/counted; tm.inv_pandya=acc.inv_pandya/counted; tm.pphh=acc.pphh/counted; tm.total=acc.total/counted; }
}
