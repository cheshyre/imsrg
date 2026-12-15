# Decisions (prep session 2: GPU port)

Each entry: time (UTC), decision, reason.

- 14:07 Check-in cron every 30 min at :13/:43 (session-only). Reason: prompt requires it; off the :00/:30 marks.
- 14:07 GPU account is `m5410_g` (sacctmgr shows m5410 and m5410_g for heinzm). CPU jobs, if any, use `m5410`.
- 14:07 Branch `nat-experiment/prep-cpu` does not exist on the remote yet; I build the CPU baseline myself and will reuse its timings if it appears later.
- 14:08 CMake: pip cmake 4.5.1 (python module wrapper broken, so call the binary in site-packages/cmake/data/bin). CMake 4 has no FindBoost and the project sets CMP0167 NEW, so I added a header-only `BoostConfig.cmake` shim in `tools/cmake-boost-shim` pointing to system Boost 1.66 headers. Build-only, no source change.
- 14:10 Compiler/BLAS: PrgEnv-gnu (g++ 14.3) with cray-libsci 26.03 (OpenMP variant, dynamically linked), system GSL. Reason: default Perlmutter environment; dynamic dgemm_ allows LD_PRELOAD interposers (counter, NVBLAS).
- 14:12 CPU build unloads craype-accel-nvidia80 so CC does not link libcudart/GTL into the CPU binary.
- 14:12 Builds run on the login node with 8 make jobs (~2.5 min). Reason: within the 8-core login limit; costs no node-hours. Same CPU architecture (Milan) as GPU nodes. Every build is still checked on a compute node.
- 14:13 Profiling tool: own LD_PRELOAD dgemm_ interposer (`tools/gpu-prep/gemm_count.c`) that records calls, time, flops by size bucket, whether called inside an OpenMP parallel region, and top shapes; plus the code's own profiler table and perf.
- 14:14 The 3N file has the exact expected size (51,715,949,000 B) and a 2024 timestamp: ready. The 2B file `TwBME-...me2j.gz` is not in the directory yet. First profile runs use the Minnesota potential (the BLAS shapes depend on emax and the basis, not on the interaction; the number of flow steps does), to be redone with EM 2B when it arrives.
