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
- 14:24 Build check of the CPU build on a GPU node (job 63246325) passes: EHF, Core Energy, OBDM trace exact; R2_p1_IMSRG 53.786476645077.
- 14:34 Fixed the dgemm interposer: the wrapper process (/usr/bin/time) also loaded it and overwrote the output with zero counts; it now writes only from a process that called dgemm, and dumps every 60 s so runs killed by a time limit keep a profile.
- 14:50 First profile (Minnesota, emax 6, with OBDM, 64 threads): dgemm is 214 s of ~1020 s total thread time (21%); perf puts dgemm kernels at ~6% of samples, AddInversePandyaTransformation (no BLAS) at 40%. CPU utilization only ~1.5 cores of 64. Thread scaling of the ground state: 34 s (16 thr), 36 s (32), 43 s (64). Four packed 16-thread runs each take 35 s. Decision: all further GPU-node runs default to 16 threads per run, and packing is a first-class configuration.
- 14:50 IMSRG(3) Minnesota emax 4 e3max_imsrg 8 under perf+interposer segfaulted (exit 139) in comm233_pp_hh. Retrying without perf, with ulimit -s unlimited and OMP_STACKSIZE=256M.
- 14:58 2B file TwBME...emax16_e2max32.me2j.gz is ready (size stable 5 min, gzip -t OK). Profiles from now on use EM 1.8/2.0 NN-only (3bme=none).
- 14:59 Time per density transformation: the code prints no per-transformation progress, so I time stdout lines (gawk systime) and take (end of OBDM - start of OBDM)/N where the run finishes, and the R2_p1 transformation time as a proxy elsewhere (same kind of one-body operator transformation).
- 14:59 Step A test uses NVBLAS from HPC SDK 26.5 (CUDA 13.2) with libsci_gnu_mp as CPU fallback, tile 2048, all 4 GPUs or GPU 0 only.
