// Host glue for the GPU offload of comm222_pp_hh_221ss + comm222_phss (IMSRG_USE_GPU=ON only).
// Builds index tables from the ModelSpace once, stages X and Y in pinned memory, runs the kernels in
// CommutatorGPU_kernels.cu and adds the result to Z. Unsupported cases return false and the CPU code runs.
#include "CommutatorGPU.hh"
#include "CommutatorGPU_tables.hh"
#include "ModelSpace.hh"
#include "Operator.hh"
#include "armadillo"
#include <omp.h>
#include <cstdlib>
#include <cstring>
#include <cstdio>
#include <string>
#include <algorithm>

namespace CommutatorGPU {

static bool disabled = false;
static bool tables_ok = false;
static uint64_t table_sig = 0;
static int nch_cached = 0;
static std::vector<long> chOff_cached;
static std::vector<int> chN_cached;
static int norb_cached = 0;

static uint64_t fnv(uint64_t h, uint64_t v){ for(int b=0;b<8;b++){ h ^= (v>>(8*b))&0xff; h *= 1099511628211ULL; } return h; }

static uint64_t Signature(ModelSpace& ms){
  uint64_t h=1469598103934665603ULL;
  int norb = ms.all_orbits.size();
  h=fnv(h,norb); h=fnv(h,ms.GetNumberTwoBodyChannels()); h=fnv(h,ms.GetNumberTwoBodyChannels_CC());
  for (int i=0;i<norb;i++){ Orbit& o=ms.GetOrbit(i); double occ=o.occ; uint64_t ob; std::memcpy(&ob,&occ,8);
    h=fnv(h,o.n); h=fnv(h,o.l); h=fnv(h,o.j2); h=fnv(h,(uint64_t)(o.tz2+8)); h=fnv(h,ob); }
  for (int ch=0; ch<ms.GetNumberTwoBodyChannels(); ch++) h=fnv(h,ms.GetTwoBodyChannel(ch).GetNumberKets());
  return h;
}

static bool Build(ModelSpace& ms){
  cgpu::Tables T;
  T.norb = ms.all_orbits.size();
  T.nkg = ms.GetKetIndex(T.norb-1,T.norb-1)+1;
  for (int i=0;i<T.norb;i++){ Orbit& o=ms.GetOrbit(i); T.j2.push_back(o.j2); T.l.push_back(o.l); T.tz2.push_back(o.tz2); T.occ.push_back(o.occ);}
  int jjmax=0; for (int i=0;i<T.norb;i++) jjmax=std::max(jjmax,T.j2[i]);
  T.nch = ms.GetNumberTwoBodyChannels();
  T.ketmapStd.assign((size_t)T.nch*T.nkg,-1);
  long off=0; int maxJ=0;
  for (int ch=0; ch<T.nch; ch++){
    TwoBodyChannel& tbc = ms.GetTwoBodyChannel(ch);
    if ((int)ms.GetTwoBodyChannelIndex(tbc.J,tbc.parity,tbc.Tz)!=ch) return false;
    int n = tbc.GetNumberKets();
    T.chJ.push_back(tbc.J); T.chN.push_back(n); T.chOff.push_back(off); T.chKetOff.push_back(T.ketP.size());
    maxJ=std::max(maxJ,tbc.J); T.maxN=std::max(T.maxN,n);
    std::vector<double> wpp(n,0.0), whh(n,0.0);
    auto& pp=tbc.GetKetIndex_pp(); auto& hh=tbc.GetKetIndex_hh(); auto& phk=tbc.GetKetIndex_ph();
    for (auto k: pp) wpp[k]+=1.0;
    for (size_t i=0;i<hh.size();i++){ wpp[hh[i]] += tbc.Ket_unocc_hh[i]; whh[hh[i]] += tbc.Ket_occ_hh[i]; }
    for (size_t i=0;i<phk.size();i++) wpp[phk[i]] += tbc.Ket_unocc_ph[i];
    for (int k=0;k<n;k++){ Ket& ket=tbc.GetKet(k); T.ketP.push_back(ket.p); T.ketQ.push_back(ket.q); T.wpp.push_back(wpp[k]); T.whh.push_back(whh[k]);
      T.ketmapStd[(size_t)ch*T.nkg + ms.GetKetIndex(ket.p,ket.q)] = k; }
    off += (long)n*n;
  }
  T.opSize=off;
  T.nchcc = ms.GetNumberTwoBodyChannels_CC();
  if (T.nchcc != T.nch) return false;
  T.ketmapCC.assign((size_t)T.nchcc*T.nkg,-1);
  long zo=0, xo=0, bo=0;
  for (int ch=0; ch<T.nchcc; ch++){
    TwoBodyChannel_CC& tbc = ms.GetTwoBodyChannel_CC(ch);
    if ((int)ms.GetTwoBodyChannelIndex(tbc.J,tbc.parity,tbc.Tz)!=ch) return false;
    int n = tbc.GetNumberKets();
    arma::uvec phk = arma::join_cols(tbc.GetKetIndex_hh(), tbc.GetKetIndex_ph());
    int nph = phk.n_rows;
    T.ccJ.push_back(tbc.J); T.ccN.push_back(n); T.ccNph.push_back(nph);
    T.ccKetOff.push_back(T.ccKetP.size()); T.ccPhOff.push_back(T.ccPhKets.size());
    T.ccZbarOff.push_back(zo); T.ccXbOff.push_back(xo); T.ccBOff.push_back(bo);
    maxJ=std::max(maxJ,tbc.J);
    for (int k=0;k<n;k++){ Ket& ket=tbc.GetKet(k); T.ccKetP.push_back(ket.p); T.ccKetQ.push_back(ket.q);
      T.ketmapCC[(size_t)ch*T.nkg + ms.GetKetIndex(ket.p,ket.q)] = k; }
    for (auto k: phk) T.ccPhKets.push_back(k);
    zo += 2L*n*n; xo += 2L*n*nph; bo += 4L*n*nph;
  }
  T.zbarSize=zo; T.xbSize=xo; T.bSize=bo;
  // dense copy of the ModelSpace 6j cache (valid for jj <= jjmax, J <= jjmax)
  T.D1 = (jjmax+1)/2; T.D2 = jjmax+1;
  if (maxJ >= T.D2) return false;
  T.sixj.assign((size_t)T.D1*T.D1*T.D2*T.D1*T.D1*T.D2,0.0);
  #pragma omp parallel for collapse(2)
  for (int a=0;a<T.D1;a++) for (int b=0;b<T.D1;b++)
   for (int J=0;J<T.D2;J++) for (int c=0;c<T.D1;c++) for (int d=0;d<T.D1;d++) for (int J6=0;J6<T.D2;J6++){
     size_t i = (((( (size_t)a*T.D1 + b)*T.D2 + J)*T.D1 + c)*T.D1 + d)*T.D2 + J6;
     T.sixj[i] = ms.GetCachedSixJ(2*a+1,2*b+1,J,2*c+1,2*d+1,J6);
   }
  for (int i=0;i<T.norb;i++) for (int j=i;j<T.norb;j++)
    if (T.l[i]==T.l[j] and T.j2[i]==T.j2[j] and T.tz2[i]==T.tz2[j]) { T.obI.push_back(i); T.obJ.push_back(j); }
  for (int i=0;i<T.norb;i++){ T.obcOff.push_back(T.obcList.size());
    for (int a=0;a<T.norb;a++) if (T.l[i]==T.l[a] and T.j2[i]==T.j2[a] and T.tz2[i]==T.tz2[a]) T.obcList.push_back(a); }
  T.obcOff.push_back(T.obcList.size());
  if (not cgpu::Setup(T)) return false;
  nch_cached=T.nch; chOff_cached=T.chOff; chN_cached=T.chN; norb_cached=T.norb;
  return true;
}

static bool Supported(const Operator& O){
  return O.GetJRank()==0 and O.GetTRank()==0 and O.GetParity()==0 and O.GetParticleRank()==2
         and (O.IsHermitian() or O.IsAntiHermitian());
}

static bool Offload(const Operator& X, const Operator& Y, Operator& Z, bool with122);
bool comm222ss(const Operator& X, const Operator& Y, Operator& Z){ return Offload(X,Y,Z,false); }
bool comm122_222ss(const Operator& X, const Operator& Y, Operator& Z){ return Offload(X,Y,Z,true); }

static bool Offload(const Operator& X, const Operator& Y, Operator& Z, bool with122){
  static bool first=true;
  if (first){ first=false; const char* e=getenv("IMSRG_GPU"); if (e and std::string(e)=="0") disabled=true;
              std::cout << "CommutatorGPU: comm222 offload " << (disabled? "disabled (IMSRG_GPU=0)" : "enabled") << std::endl; }
  if (disabled or omp_in_parallel()) return false;
  if (not (Supported(X) and Supported(Y) and Supported(Z))) return false;
  ModelSpace& ms = *(Z.GetModelSpace());
  if (X.GetModelSpace()!=&ms and Signature(*X.GetModelSpace())!=Signature(ms)) return false;
  double t0 = omp_get_wtime();
  uint64_t sig = Signature(ms);
  if (not tables_ok or sig!=table_sig){
    tables_ok = Build(ms);
    if (not tables_ok){ std::cout << "CommutatorGPU: setup failed or case not supported, using CPU code" << std::endl; disabled=true; return false; }
    table_sig = sig;
    X.profiler.timer["comm222_gpu_setup"] += omp_get_wtime()-t0;
    t0 = omp_get_wtime();
  }
  double* hX=cgpu::StageX(); double* hY=cgpu::StageY(); double* hZ=cgpu::StageZ(); double* hZ1=cgpu::StageZ1();
  #pragma omp parallel for schedule(dynamic,1)
  for (int ch=0; ch<nch_cached; ch++){
    long ne=(long)chN_cached[ch]*chN_cached[ch]; if (!ne) continue;
    std::memcpy(hX+chOff_cached[ch], X.TwoBody.GetMatrix(ch,ch).memptr(), ne*8);
    std::memcpy(hY+chOff_cached[ch], Y.TwoBody.GetMatrix(ch,ch).memptr(), ne*8);
  }
  if (with122){
    std::memcpy(cgpu::StageX1(), X.OneBody.memptr(), (size_t)norb_cached*norb_cached*8);
    std::memcpy(cgpu::StageY1(), Y.OneBody.memptr(), (size_t)norb_cached*norb_cached*8);
  }
  double t1 = omp_get_wtime();
  cgpu::Times tm;
  cgpu::Run(X.IsHermitian()?1:-1, Y.IsHermitian()?1:-1, Z.IsHermitian()?1:-1, with122, tm);
  double t2 = omp_get_wtime();
  #pragma omp parallel for schedule(dynamic,1)
  for (int ch=0; ch<nch_cached; ch++){
    long ne=(long)chN_cached[ch]*chN_cached[ch]; if (!ne) continue;
    double* zp = Z.TwoBody.GetMatrix(ch,ch).memptr(); const double* s = hZ+chOff_cached[ch];
    for (long e=0;e<ne;e++) zp[e] += s[e];
  }
  double* z1 = Z.OneBody.memptr();
  for (long e=0;e<(long)norb_cached*norb_cached;e++) z1[e] += hZ1[e];
  double t3 = omp_get_wtime();
  X.profiler.timer["comm222_gpu_pack"] += t1-t0;
  X.profiler.timer["comm222_gpu_h2d"] += tm.h2d;
  X.profiler.timer["comm222_gpu_kernels"] += tm.kernels;
  X.profiler.timer["comm222_gpu_d2h"] += tm.d2h;
  X.profiler.timer["comm222_gpu_unpack"] += t3-t2;
  X.profiler.timer["comm222_gpu"] += t3-t0;
  X.profiler.counter["N_comm222_gpu"] += 1;
  if (with122) X.profiler.counter["N_comm122_gpu"] += 1;
  return true;
}

} // namespace CommutatorGPU
