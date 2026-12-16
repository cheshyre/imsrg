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
- 15:09 NVBLAS needs GPUs requested explicitly (--gpus-per-node=4 in sbatch, --gpus=N on srun). Without them it logs "No device selected" and, worse, returns wrong results for large dgemm (emax 8 Core Energy -154.70 instead of -172.80). That run (63250257 nv_em_e8_gs_t16) is discarded.
- 15:33 The dgemm interposer had been built with the Cray cc wrapper, which linked darshan, MPI, CUDA into it; runs with it were up to ~20x slower (IMSRG(3) reached step 1 instead of step 24 in 25 min; emax 8 used 1.8 of 16 cores). Rebuilt with /usr/bin/gcc (libgomp, libc, libdl only). All profiles from the cc-built interposer (jobs 63246325, 63247763 Minnesota e6, 63250254 e8 t16, 63250258 imsrg3, 63250255 e10) are discarded as profiles. Plain timings from those jobs stay valid. Overhead of the gcc-built interposer is measured in job 63252909.
- 15:39 IMSRG(3) (Minnesota, emax 4, e3max_imsrg 6, 16 thr) under perf: dgemm kernels 16% of CPU samples, rest is six-j lookups, 3-body index/storage access, comm333/233/223/332 loops, malloc/free, OpenMP barriers. Largest dgemm shapes are m=n~5000-5800, k~500-750 (comm-level products in 3-body channels).
- 15:40 Branch prep-cpu exists (campaign of 46 CPU jobs running). I will reuse its CPU-node timings where they match my cases, and run a few same-binary CPU-node packing runs myself (job prep-gpu-cpupack, account m5410) so that GPU-node vs CPU-node is like for like.
- 15:41 Step B decision pending the clean emax 10/12 dgemm shares (jobs prep-gpu-e10gemm, prep-gpu-e12gemm) and the NVBLAS IMSRG(3) run, which is a direct measurement of what offloading every large dgemm buys.
- 15:48 Even the gcc-built interposer slowed runs 4.5x (e6 OBDM 16 thr: 462 s vs 102 s plain; perf: 102 s): its global omp critical serialized ~700k dgemm calls. Rewrote it lock-free (per-thread tables merged at exit). Cancelled e10gemm/e12gemm (63253297/8). BLAS share is now taken from perf (share of samples in libsci) and wall time from plain runs; the interposer gives call counts and shapes, and its timing only after its overhead is checked (job prep-gpu-prof3 repeats e6 OBDM with it).
- 15:48 GPU-node thread choice for IMSRG(2) emax 8: 16 thr 400-410 s when 4 runs share the node, 32 thr 354 s, 64 thr 368 s alone. So 4 packed 16-thread runs give 4 results in ~410 s vs 1 result in 354 s: packing gives 3.5x the throughput.
- 16:08 The lock-free counter is still 4.5x slower (464 s vs 102 s), so the overhead is not the lock. Not investigated further: perf costs nothing (102.5 s vs 102.2 s) and gives the BLAS share; the counter is used only for call counts and shapes, not timings.
- 16:50 **Step B not done (decision).** BLAS share of CPU samples (perf, libsci): IMSRG(2) e6 with OBDM 8%, e8 ground state 12%; IMSRG(3) Minnesota emax 4: e3max_imsrg 6 17%, e3max_imsrg 8 6% (falls, because the 3-body loops grow faster than the products). Amdahl bound with infinitely fast, free offload: 1/(1-0.17) = 1.2x at best. A GPU node has 64 cores against 128 on a CPU node and runs packed jobs at the same per-run speed, so it would need >2x per run just to tie. Step A (NVBLAS) measured slower in every case (e8 1.4-1.8x, e10 1.7x, IMSRG(3) 1.02-1.17x). The profile says an explicit cuBLAS offload cannot pay off, so I spend the remaining time on characterization instead. No source change is on the branch; the CPU path is untouched by construction.
- 16:50 Recommendation that follows from the data: use the GPU allocation, if at all, as extra CPU capacity (4 packed 16-thread runs per GPU node, GPUs idle), worth half a CPU node per node-hour.
- 16:51 nsys on NVBLAS, 1 GPU, e8 ground state, 16 thr (job 63255624): GPU kernels 0.63 s in total (22,754 offloaded dgemm, cutlass DGEMM tensor-core kernels), host-device copies 5.8 s GPU time (87.6 GB H2D + 47.2 GB D2H), but the CUDA API calls NVBLAS makes per offloaded call cost ~1,590 s summed over threads (cudaHostRegister 414 s, cudaFree 403 s, cudaEventCreate 234 s, cudaMalloc 212 s, cudaStreamCreate 201 s, cudaHostUnregister 126 s). That overhead, not the transfers, is why Step A is slower. An explicit offload with persistent buffers would remove it, but the BLAS share bounds what is left (see Step B decision).
- 20:08 Emax 10 density run finished (job 63255638): 30.9 s per transformation at 16 threads, 12,006 s in total. Report finalized; no further jobs.

## 2026-12-16 01:15 UTC — follow-up: systematic GPU analysis (user request)
- Request: what would it take for the code to run faster on GPUs (memory layout, commutator architecture); separate document.
- Decision: write `GPU_ANALYSIS.md` (separate from REPORT.md) and back it with a measured prototype rather than estimates alone.
  Reason: the IMSRGProfiler tables show comm222 (pp/hh + ph) is 70-74% of the IMSRG(2) wall time at emax 8-12, and its cost is in
  gathers (Pandya transforms), not GEMM, so a roofline estimate alone would rest on an assumed gather efficiency.
- Prototype `tools/gpu-prep/g222/`: standalone benchmark that links the existing static libraries, builds the real ModelSpace,
  random X (anti-Hermitian) and Y (Hermitian), times the library's comm222_phss / comm222_pp_hhss / comm122ss on CPU and a
  straight CUDA port (gather kernels + cuBLAS, operators resident on the device), and checks GPU vs CPU element by element.
  No file in src/ is touched, so the default CPU build is unchanged (no CMake option needed).
- Budget: debug-queue jobs plus a few short regular jobs; expected < 10 node-hours.

## 2026-12-16 01:20-02:55 UTC — follow-up decisions
- 01:20 Step B implemented after all, behind IMSRG_USE_GPU (default OFF). Reason: g222 showed comm222 55-59x faster per call on an A100
  (emax 10-14) with 1e-15 agreement; the earlier "BLAS share" bound only applies to NVBLAS. Hook placed in CommutatorScalarScalar so the
  CPU functions themselves are untouched; unsupported cases (tensor, IMSRG(3), non-(anti)Hermitian, inside omp parallel) fall back.
- 01:26 Verified the default build: rebuilt with the option OFF into builds/cpu2; Commutator.cc.o disassembly differs from the baseline
  only in 4 __LINE__ constants. Re-verified after the comm122 hook change (same 4 constants).
- 01:31 Added the cpuflat control (GPU algorithm on 16 CPU threads). Reason: to separate code quality from hardware; result 2.2-2.3x of
  the 55-59x is code, ~25x hardware. Reported prominently because it means today's offload is ~break-even against an optimized CPU code.
- 01:40 Added comm122ss to the offload (X, Y already on device; it became the largest host commutator at 17% of the emax 10 offload run).
  Built into builds/gpu2 so queued jobs kept the binary they were submitted with.
- 01:47 Cancelled my own pending job 63293816 (prep-gpu-e14gpu, comm222-only binary) and resubmitted as prep-gpu-e14gpu2 with gpu2.
  Packed comm222-only jobs (gBpack*) kept running as the Tier 1 data point.
- 01:29 emax 14: 32 threads per run (CPU node 4 packed; GPU 1 run). Reason: ~83 GB host memory per run limits packing (CPU node 4-5,
  GPU node 2); compared per flow step after a 45-minute cut, since a full emax 14 CPU flow would take many hours.
- 01:56 Added an operator-algebra benchmark (copy, +=, scale, Norm) because the post-offload host time is dominated by these operations;
  the Tier 2/3 projections use its measured 29-95x ratios rather than assumed bandwidth ratios.
- Projections (Tier 0/2/3, NN+3N) are labelled as such in GPU_ANALYSIS.md; all speedups use the library CPU code as baseline unless stated.
