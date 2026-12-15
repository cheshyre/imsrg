# STATUS (prep-gpu) — updated 16:55 UTC Dec 15
- Verdict so far: GPU nodes lose for every workload. CPU node 8x16 thr gives 2.0x the results/node-hour of a GPU node 4x16 (same per-run speed: e8 407 s, e10 ~2060 s). NVBLAS slower everywhere.
- Step B NOT done: BLAS share <=17% (perf) -> <=1.2x bound; logged in DECISIONS.md.
- nsys: NVBLAS overhead is CUDA API setup per call (~1,590 thread-s per e8 run), kernels 0.6 s, copies 5.8 s.
- Running: prof3 (e10 perf), e12perf (t64), e12pack4 (GPU) / e12pack8 (CPU), obdm (e8 done 6.1 s/transf; e10 running), nvobdm (e8 NVBLAS).
- Next: collect, write REPORT.md + summary.json, push. Target: report done ~21:00 UTC Dec 15.
