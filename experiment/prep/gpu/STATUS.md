# STATUS (prep-gpu) — updated 16:09 UTC Dec 15
- Done: CPU build+check PASS; NVBLAS (Step A) check PASS. EM NN-only O16 e8 gs: CPU 16thr 403 s, 64thr 368 s; NVBLAS 4GPU 744 s, 1GPU 550 s.
- Done: perf BLAS share: e6 OBDM 8%, e8 gs 12%, IMSRG(3) e4/e3max6 16%. IMSRG(3) NVBLAS slower than CPU (step 14 at 1026 s vs 882 s).
- Done: packing on GPU node: 4x16thr e8 gs ~407 s each; e6 OBDM ~107 s each.
- Running: e10 (clean t16, NVBLAS), e12 perf t64, IMSRG(3) e3max8 perf+NVBLAS, NN+3N e8/e10, CPU-node pack8 (same binary), GPU pack4 e10.
- Next: decide Step B from e10/e12/e3max8 BLAS share (likely skip: Amdahl bound <1.2x); then characterization tables + REPORT.
