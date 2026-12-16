// Shared host/device description of the comm222 data layout (prep-gpu benchmark only; not part of imsrg++).
#pragma once
#include <vector>
#include <cstddef>

struct G222Tables {
  int emax=0, norb=0, nch=0, nchcc=0, D1=0, D2=0;
  long nkg=0;                       // number of global kets p<=q
  int hX=1, hY=1, hZ=1;             // hermiticity signs
  std::vector<int> j2, l, tz2; std::vector<double> occ;               // orbits
  std::vector<int> chJ, chN, chKetOff; std::vector<long> chOff;        // standard channels
  std::vector<int> ketP, ketQ; std::vector<double> w;                  // concatenated kets, pp/hh weight
  std::vector<int> ketmapStd;                                          // nch*nkg, -1 = absent
  std::vector<int> ccJ, ccN, ccNph, ccKetOff, ccPhOff; std::vector<long> ccZbarOff, ccXbOff, ccBOff;
  std::vector<int> ccKetP, ccKetQ, ccPhKets;
  std::vector<int> ketmapCC;                                           // nchcc*nkg
  std::vector<double> sixj;                                            // D1^4*D2^2
  long opSize=0, zbarSize=0, xbSize=0, bSize=0; int maxN=0;
};

struct G222Timing {
  double h2d_xy=0, pandya_fwd=0, zbar_gemm=0, zbar_sym=0, inv_pandya=0, pphh=0, d2h_z=0, total=0;
  double dev_mem_gb=0;
};

// Runs the GPU version of comm222_phss + comm222_pp_hhss: Z += [X,Y]_2b(pp/hh + ph).
// Z must be zero on entry. Times are per call (mean over reps after one warm-up), in seconds.
// Bandwidth-bound operator algebra on the device (copy, axpy, scale, norm) over opSize doubles; seconds per op.
void g222_gpu_algebra(long n, int reps, double& t_copy, double& t_axpy, double& t_scal, double& t_norm);
void g222_cpuflat_run(const G222Tables& T, const double* X, const double* Y, double* Z, int reps, G222Timing& t);
void g222_gpu_run(const G222Tables& T, const double* X, const double* Y, double* Z, int reps, G222Timing& t);
