// prep-gpu benchmark: comm222 (pp/hh + ph) on CPU (library code) vs GPU port (g222_gpu.cu).
// Usage: g222 <emax> [gpu_reps=3] [cpu_reps=2] [mode=all|stats|cpu]
#include "ModelSpace.hh"
#include "Operator.hh"
#include "Commutator.hh"
#include "UnitTest.hh"
#include "g222.hh"
#include <omp.h>
#include <cstdio>
#include <cmath>
#include <string>
#include <algorithm>

int main(int argc, char** argv){
  int emax = argc>1? atoi(argv[1]) : 4;
  int reps = argc>2? atoi(argv[2]) : 3;
  int cpureps = argc>3? atoi(argv[3]) : 2;
  std::string mode = argc>4? argv[4] : "all";
  double t0 = omp_get_wtime();
  ModelSpace ms(emax, "O16", "O16");
  G222Tables T; T.emax=emax;
  T.norb = ms.all_orbits.size();
  T.nkg = ms.GetKetIndex(T.norb-1,T.norb-1)+1;
  for (int i=0;i<T.norb;i++){ Orbit& o=ms.GetOrbit(i); T.j2.push_back(o.j2); T.l.push_back(o.l); T.tz2.push_back(o.tz2); T.occ.push_back(o.occ);}
  T.nch = ms.GetNumberTwoBodyChannels();
  T.ketmapStd.assign((size_t)T.nch*T.nkg,-1);
  long off=0; int maxJ=0; double fl_pphh=0, fl_pphh_cpu=0; long maxN=0;
  for (int ch=0; ch<T.nch; ch++){
    TwoBodyChannel& tbc = ms.GetTwoBodyChannel(ch);
    int n = tbc.GetNumberKets();
    T.chJ.push_back(tbc.J); T.chN.push_back(n); T.chOff.push_back(off); T.chKetOff.push_back(T.ketP.size());
    maxJ=std::max(maxJ,tbc.J); maxN=std::max<long>(maxN,n);
    std::vector<double> w(n,0.0);
    auto& pp=tbc.GetKetIndex_pp(); auto& hh=tbc.GetKetIndex_hh(); auto& phk=tbc.GetKetIndex_ph();
    for (auto k: pp) w[k]+=1.0;
    for (size_t i=0;i<hh.size();i++) w[hh[i]] += tbc.Ket_unocc_hh[i]-tbc.Ket_occ_hh[i];
    for (size_t i=0;i<phk.size();i++) w[phk[i]] += tbc.Ket_unocc_ph[i];
    for (int k=0;k<n;k++){ Ket& ket=tbc.GetKet(k); T.ketP.push_back(ket.p); T.ketQ.push_back(ket.q); T.w.push_back(w[k]);
      T.ketmapStd[(size_t)ch*T.nkg + ms.GetKetIndex(ket.p,ket.q)] = k; }
    off += (long)n*n;
    fl_pphh += 2.0*n*n*(double)n; fl_pphh_cpu += 2.0*n*n*(double)(pp.size()+hh.size()+phk.size()) + 2.0*n*n*hh.size();
  }
  T.opSize=off; T.maxN=maxN;
  T.nchcc = ms.GetNumberTwoBodyChannels_CC();
  T.ketmapCC.assign((size_t)T.nchcc*T.nkg,-1);
  long zo=0, xo=0, bo=0; double fl_zbar=0, sum_nph=0; long maxNcc=0;
  for (int ch=0; ch<T.nchcc; ch++){
    TwoBodyChannel_CC& tbc = ms.GetTwoBodyChannel_CC(ch);
    int n = tbc.GetNumberKets();
    arma::uvec phk = arma::join_cols(tbc.GetKetIndex_hh(), tbc.GetKetIndex_ph());
    int nph = phk.n_rows;
    T.ccJ.push_back(tbc.J); T.ccN.push_back(n); T.ccNph.push_back(nph);
    T.ccKetOff.push_back(T.ccKetP.size()); T.ccPhOff.push_back(T.ccPhKets.size());
    T.ccZbarOff.push_back(zo); T.ccXbOff.push_back(xo); T.ccBOff.push_back(bo);
    maxJ=std::max(maxJ,tbc.J); maxNcc=std::max<long>(maxNcc,n);
    for (int k=0;k<n;k++){ Ket& ket=tbc.GetKet(k); T.ccKetP.push_back(ket.p); T.ccKetQ.push_back(ket.q);
      T.ketmapCC[(size_t)ch*T.nkg + ms.GetKetIndex(ket.p,ket.q)] = k; }
    for (auto k: phk) T.ccPhKets.push_back(k);
    zo += 2L*n*n; xo += 2L*n*nph; bo += 4L*n*nph;
    fl_zbar += 2.0*n*(2.0*n)*(2.0*nph); sum_nph += nph;
  }
  T.zbarSize=zo; T.xbSize=xo; T.bSize=bo;
  T.D1 = emax+1; T.D2 = 2*emax+2;
  if (maxJ >= T.D2){ fprintf(stderr,"maxJ %d exceeds 6j table\n",maxJ); return 1; }
  T.sixj.assign((size_t)T.D1*T.D1*T.D2*T.D1*T.D1*T.D2,0.0);
  #pragma omp parallel for collapse(2)
  for (int a=0;a<T.D1;a++) for (int b=0;b<T.D1;b++)
   for (int J=0;J<T.D2;J++) for (int c=0;c<T.D1;c++) for (int d=0;d<T.D1;d++) for (int J6=0;J6<T.D2;J6++){
     size_t i = (((( (size_t)a*T.D1 + b)*T.D2 + J)*T.D1 + c)*T.D1 + d)*T.D2 + J6;
     T.sixj[i] = ms.GetCachedSixJ(2*a+1,2*b+1,J,2*c+1,2*d+1,J6);
   }
  T.hX=-1; T.hY=+1; T.hZ=+1;
  double inv_terms=0, inv_elems=0, fwd_terms=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:inv_terms,inv_elems)
  for (int ch=0; ch<T.nch; ch++){
    int n=T.chN[ch], o=T.chKetOff[ch], J=T.chJ[ch];
    for (int ib=0; ib<n; ib++) for (int ik=ib; ik<n; ik++){
      int i=T.ketP[o+ib], j=T.ketQ[o+ib], k=T.ketP[o+ik], l=T.ketQ[o+ik];
      int a=T.j2[i], b=T.j2[j], c=T.j2[k], d=T.j2[l];
      inv_elems += 1;
      for (int Jp=std::max(std::abs(a-d),std::abs(c-b))/2; Jp<=std::min(a+d,c+b)/2; Jp++) if (std::fabs(ms.GetCachedSixJ(a,b,J,c,d,Jp))>=1e-8) inv_terms+=1;
      if (k!=l && i!=j) for (int Jp=std::max(std::abs(b-d),std::abs(c-a))/2; Jp<=std::min(b+d,c+a)/2; Jp++) if (std::fabs(ms.GetCachedSixJ(b,a,J,c,d,Jp))>=1e-8) inv_terms+=1;
    }
  }
  for (int ch=0; ch<T.nchcc; ch++) fwd_terms += (double)T.ccN[ch]*2*T.ccNph[ch];
  double t_setup = omp_get_wtime()-t0;
  printf("STATS emax=%d norb=%d nkets_global=%ld nch=%d nchcc=%d maxN=%ld maxNcc=%ld op2b_GB=%.4f zbar_GB=%.4f xb_GB=%.4f b_GB=%.4f sixj_GB=%.4f ketmaps_GB=%.4f sum_nph=%.0f "
         "flops_pphh_gpu=%.4e flops_pphh_cpu=%.4e flops_zbar=%.4e inv_elems=%.4e inv_terms=%.4e fwd_elems=%.4e setup_s=%.1f\n",
    emax,T.norb,T.nkg,T.nch,T.nchcc,maxN,maxNcc,T.opSize*8e-9,T.zbarSize*8e-9,T.xbSize*8e-9,T.bSize*8e-9,T.sixj.size()*8e-9,(T.ketmapStd.size()+T.ketmapCC.size())*4e-9,sum_nph,
    fl_pphh,fl_pphh_cpu,fl_zbar,inv_elems,inv_terms,fwd_terms,t_setup);
  fflush(stdout);
  if (mode=="stats") return 0;

  UnitTest ut(ms); ut.SetRandomSeed(1234);
  Operator X = ut.RandomOp(ms,0,0,0,2,-1);
  Operator Y = ut.RandomOp(ms,0,0,0,2,+1);
  X *= 0.01; Y *= 0.01;
  Operator Zc(ms,0,0,0,2);
  double tph=1e30, tpp=1e30, t122=1e30;
  for (int r=0;r<cpureps;r++){
    Operator Zt(ms,0,0,0,2); Zt.SetHermitian();
    double a=omp_get_wtime(); Commutator::comm222_phss(X,Y,Zt); double b=omp_get_wtime();
    Commutator::comm222_pp_hhss(X,Y,Zt); double c=omp_get_wtime();
    Operator Z1(ms,0,0,0,2); Z1.SetHermitian();
    double e=omp_get_wtime(); Commutator::comm122ss(X,Y,Z1); double f=omp_get_wtime();
    tph=std::min(tph,b-a); tpp=std::min(tpp,c-b); t122=std::min(t122,f-e);
    printf("cpu rep %d: comm222_phss %.4f comm222_pp_hhss %.4f comm122ss %.4f s (threads %d)\n",r,b-a,c-b,f-e,omp_get_max_threads()); fflush(stdout);
    if (r==cpureps-1) Zc = Zt;
  }
  printf("CPU emax=%d threads=%d comm222_phss=%.4f comm222_pp_hhss=%.4f comm122ss=%.4f\n",emax,omp_get_max_threads(),tph,tpp,t122); fflush(stdout);
  if (mode=="cpu") return 0;
  if (mode=="algebra"){
    double tc=1e30, ta=1e30, ts=1e30, tn=1e30;
    for (int r=0;r<=reps;r++){
      double a=omp_get_wtime(); Operator C = X; double b=omp_get_wtime();
      C += Y; double c=omp_get_wtime();
      C *= 0.5; double d=omp_get_wtime();
      volatile double nn = C.Norm(); (void)nn; double e=omp_get_wtime();
      if (r){ tc=std::min(tc,b-a); ta=std::min(ta,c-b); ts=std::min(ts,d-c); tn=std::min(tn,e-d); }
    }
    double gc,ga,gs,gn; g222_gpu_algebra(T.opSize, reps, gc, ga, gs, gn);
    printf("ALGEBRA emax=%d threads=%d op2b_GB=%.4f cpu_copy=%.4f cpu_add=%.4f cpu_scale=%.4f cpu_norm=%.4f gpu_copy=%.5f gpu_axpy=%.5f gpu_scale=%.5f gpu_norm=%.5f\n",
      emax, omp_get_max_threads(), T.opSize*8e-9, tc, ta, ts, tn, gc, ga, gs, gn);
    return 0;
  }
  if (mode=="cpuflat"){
    std::vector<double> Xf(T.opSize), Yf(T.opSize), Zf(T.opSize,0.0), Zcf(T.opSize);
    for (int ch=0; ch<T.nch; ch++){ int n=T.chN[ch]; if (!n) continue;
      std::copy(X.TwoBody.GetMatrix(ch,ch).memptr(), X.TwoBody.GetMatrix(ch,ch).memptr()+(long)n*n, Xf.begin()+T.chOff[ch]);
      std::copy(Y.TwoBody.GetMatrix(ch,ch).memptr(), Y.TwoBody.GetMatrix(ch,ch).memptr()+(long)n*n, Yf.begin()+T.chOff[ch]);
      std::copy(Zc.TwoBody.GetMatrix(ch,ch).memptr(), Zc.TwoBody.GetMatrix(ch,ch).memptr()+(long)n*n, Zcf.begin()+T.chOff[ch]); }
    G222Timing tf; g222_cpuflat_run(T, Xf.data(), Yf.data(), Zf.data(), reps, tf);
    double md=0, mz=0; for (long i=0;i<T.opSize;i++){ md=std::max(md,std::fabs(Zf[i]-Zcf[i])); mz=std::max(mz,std::fabs(Zcf[i])); }
    printf("CPUFLAT emax=%d threads=%d fwd=%.4f zbar_gemm=%.4f zbar_sym=%.4f inv=%.4f pphh=%.4f total=%.4f\n",emax,omp_get_max_threads(),tf.pandya_fwd,tf.zbar_gemm,tf.zbar_sym,tf.inv_pandya,tf.pphh,tf.total);
    printf("CHECKFLAT emax=%d max_abs_diff=%.3e max_abs_Z=%.3e rel=%.3e %s\n",emax,md,mz,md/std::max(mz,1e-300),(md<=1e-10*std::max(mz,1.0))?"PASS":"FAIL");
    return 0;
  }

  std::vector<double> Xf(T.opSize), Yf(T.opSize), Zf(T.opSize,0.0), Zcf(T.opSize);
  for (int ch=0; ch<T.nch; ch++){
    int n=T.chN[ch]; if (!n) continue;
    std::copy(X.TwoBody.GetMatrix(ch,ch).memptr(), X.TwoBody.GetMatrix(ch,ch).memptr()+(long)n*n, Xf.begin()+T.chOff[ch]);
    std::copy(Y.TwoBody.GetMatrix(ch,ch).memptr(), Y.TwoBody.GetMatrix(ch,ch).memptr()+(long)n*n, Yf.begin()+T.chOff[ch]);
    std::copy(Zc.TwoBody.GetMatrix(ch,ch).memptr(), Zc.TwoBody.GetMatrix(ch,ch).memptr()+(long)n*n, Zcf.begin()+T.chOff[ch]);
  }
  G222Timing tm;
  g222_gpu_run(T, Xf.data(), Yf.data(), Zf.data(), reps, tm);
  double md=0, mz=0; long imax=0;
  for (long i=0;i<T.opSize;i++){ double dd=std::fabs(Zf[i]-Zcf[i]); if (dd>md){md=dd;imax=i;} mz=std::max(mz,std::fabs(Zcf[i])); }
  printf("GPU emax=%d dev_mem_GB=%.3f h2d_xy=%.4f fwd=%.4f zbar_gemm=%.4f zbar_sym=%.4f inv=%.4f pphh=%.4f total=%.4f d2h_z=%.4f\n",
    emax,tm.dev_mem_gb,tm.h2d_xy,tm.pandya_fwd,tm.zbar_gemm,tm.zbar_sym,tm.inv_pandya,tm.pphh,tm.total,tm.d2h_z);
  printf("CHECK emax=%d max_abs_diff=%.3e max_abs_Z=%.3e rel=%.3e at=%ld %s\n",emax,md,mz,md/std::max(mz,1e-300),imax, (md<=1e-10*std::max(mz,1.0))?"PASS":"FAIL");
  return 0;
}
