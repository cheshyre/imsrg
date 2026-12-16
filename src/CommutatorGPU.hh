// GPU offload of the IMSRG(2) comm222 terms (comm222_pp_hh_221ss + comm222_phss). Only built with IMSRG_USE_GPU=ON.
#ifndef CommutatorGPU_hh
#define CommutatorGPU_hh 1
class Operator;
namespace CommutatorGPU {
  // Adds the pp/hh (incl. 221 one-body) and ph parts of [X,Y] to Z on the GPU.
  // Returns false without touching Z when the case is not supported (caller then runs the CPU code).
  // Runtime switch: IMSRG_GPU=0 disables the offload.
  bool comm222ss(const Operator& X, const Operator& Y, Operator& Z);
  // Same, plus comm122ss.
  bool comm122_222ss(const Operator& X, const Operator& Y, Operator& Z);
}
#endif
