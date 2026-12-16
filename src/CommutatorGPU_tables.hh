// Data layout shared between the host glue (CommutatorGPU.cc) and the CUDA kernels (CommutatorGPU_kernels.cu).
// Only compiled when IMSRG_USE_GPU=ON.
#ifndef CommutatorGPU_tables_hh
#define CommutatorGPU_tables_hh 1
#include <vector>
#include <cstddef>

namespace cgpu {

struct Tables {
  int norb=0, nch=0, nchcc=0, D1=0, D2=0, maxN=0;
  long nkg=0;                                                          // number of global kets p<=q
  std::vector<int> j2, l, tz2; std::vector<double> occ;               // orbits
  std::vector<int> chJ, chN, chKetOff; std::vector<long> chOff;        // standard channels (scalar: (ch,ch) blocks)
  std::vector<int> ketP, ketQ; std::vector<double> wpp, whh;           // concatenated kets, ladder weights
  std::vector<int> ketmapStd;                                          // nch*nkg, -1 = absent
  std::vector<int> ccJ, ccN, ccNph, ccKetOff, ccPhOff; std::vector<long> ccZbarOff, ccXbOff, ccBOff;
  std::vector<int> ccKetP, ccKetQ, ccPhKets;
  std::vector<int> ketmapCC;                                           // nchcc*nkg
  std::vector<double> sixj;                                            // D1^4*D2^2, ((((a*D1+b)*D2+J)*D1+c)*D1+d)*D2+J6
  std::vector<int> obI, obJ;                                           // one-body pairs (i<=j, same l,j2,tz)
  std::vector<int> obcOff, obcList;                                    // per orbit: orbits with the same l,j2,tz (norb+1 offsets)
  long opSize=0, zbarSize=0, xbSize=0, bSize=0;
};

struct Times { double h2d=0, kernels=0, d2h=0; };

// Upload tables and allocate device + pinned host buffers. Returns false (and frees everything) if it does not fit.
bool Setup(const Tables& T);
void Release();
// Pinned host staging buffers of size opSize (X, Y in; Z out) and norb*norb (X1, Y1 in; Z1 out).
double* StageX(); double* StageY(); double* StageZ(); double* StageZ1(); double* StageX1(); double* StageY1();
// Z2 = [X,Y]_(pp/hh + ph) two-body part (+ comm122 if with122), Z1 = 221 one-body part, from the staged X, Y (X1, Y1).
void Run(int hX, int hY, int hZ, bool with122, Times& t);

} // namespace cgpu
#endif
