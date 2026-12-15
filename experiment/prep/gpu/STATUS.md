# STATUS (prep-gpu) — updated 15:23 UTC Dec 15
- Done: CPU build + check PASS on GPU node; Minnesota e6 profile (dgemm ~21% CPU time, 64 thr scale badly; 16 thr best); 2B file ready 14:58.
- Done: NVBLAS Step A works only with --gpus-per-node; check PASS; e6 gs 38.9 s (NVBLAS) vs 35.6 s (CPU), 16 thr.
- Running: 63250254 e8prof, 63250255 e10prof (16 thr+gemm), 63250256 e10t64, 63250258 imsrg3, 63251464 imsrg3perf, 63251156 nvblasA2.
- Finding: IMSRG(3) has large dgemm (m=n~5800,k~700, 4 GF/s on CPU inside OMP loop) -> Step B candidate. IMSRG(2) dgemm small share.
- Next: read e8/e10 profiles + IMSRG(3) perf; decide Step B site; write cuBLAS offload behind IMSRG_USE_GPU.
