# GPU nodes for the IMSRG code on Perlmutter: prep session 2 report

> **Update 16 Dec 2026 (follow-up analysis, see `GPU_ANALYSIS.md`):** the Step B reasoning below was incomplete. The BLAS-share bound holds for NVBLAS, but the non-BLAS Pandya gathers that dominate comm222 also port well. An explicit offload of comm122 + comm222 is now on the branch behind `IMSRG_USE_GPU` (default OFF, CPU build unchanged): 2.94-3.40x faster per run and **1.47-1.70x the results per node-hour of a CPU node** at emax 8-12 (identical results), ~1.1x at emax 14 (host memory), and about break-even against a CPU code given the same flat-table rewrite (**projection**). The verdict table below remains correct for NVBLAS and for CPU-only use of GPU nodes.

Branch `nat-experiment/prep-gpu`, 15-16 Dec 2026. Every number is a measurement unless marked **estimate** or **derived**.
Raw data: `data/runs.csv` (one row per run), `data/ledger.csv` (node-hours), `data/profiles/` (perf, dgemm shapes, nsys). Decisions with reasons: `DECISIONS.md`.

## Verdict per workload

**Do not use GPU nodes for this code.** The quick port (NVBLAS drop-in) is slower or at best equal for every workload. A GPU node has half the CPU cores of a CPU node, and its GPUs cannot make up the difference because matrix products are only 8-22% of the CPU time.

The deciding number: a GPU node, even used purely as a CPU (4 packed 16-thread runs, GPUs idle, its best configuration), gives **0.50x** the results per node-hour of a CPU node (8 packed 16-thread runs). Each run takes the same time on either node type (emax 8: 407 s vs 407 s; emax 10: 2069 s vs 2053 s; emax 12: 7498 s vs 7516 s).

| Workload (O16, EM 1.8/2.0 NN-only) | CPU node: results/node-h (8 x 16 thr) | GPU node, CPU only (4 x 16 thr) | GPU node, NVBLAS (16 thr + GPU per run) | Best GPU / CPU | Use GPU nodes? |
|---|---|---|---|---|---|
| IMSRG(2) ground state, emax 8 | 70.7 | 35.4 | 23.9 (4 x 1 GPU, 602 s/run) | **0.50** | No |
| IMSRG(2) ground state, emax 10 | 14.0 | 7.0 | 1.0 (1 run, 4 GPUs, 3513 s); packed not run | **0.50** | No |
| IMSRG(2) ground state, emax 12 | 3.83 | 1.92 | ~1.9 **estimate** (1 GPU at 36.4 s/flow step vs 35.9 s on CPU) | **0.50** | No |
| Density (compute_obdm), emax 6 (100 transformations) | 276 densities | 134 | 34 (1 run, 4 GPUs, 105 s) | **0.49** | No |
| Density, emax 8 (190 transformations), per transformation | 4,700 transf. **derived** (8 x 6.1 s) | 2,350 **derived** (4 x 6.1 s) | 1,620 **derived** (4 x 8.9 s) | **0.50** | No |
| Density, emax 10 (322 transformations), per transformation | 930 transf. **derived** (8 x 30.9 s) | 465 **derived** (4 x 30.9 s) | not run | **0.50** | No |
| IMSRG(3), Minnesota emax 4, e3max_imsrg 6 / 8 (time per flow step, 16 thr) | 8 runs at 58.9 / 205 s per step **derived** | 4 runs at 58.9 / 205 s | 69.9 / 210 s per step (1.19x / 1.02x slower) | **0.50** **derived** | No |

- "Derived" rows multiply a measured single-run time by the number of runs a node can hold. Packing never changed the per-run time by more than 2-6% in any packed test (emax 6 density, emax 8, 10, 12), so this is safe, but those exact packed runs were not done.
- The only use of the GPU allocation found worthwhile: if its node-hours would otherwise go unused, run **CPU-only packed jobs** there (4 x 16 threads, no NVBLAS). They run at exactly the CPU-node speed per run, i.e. half a CPU node per node-hour.
- **Step A (NVBLAS) is slower in every case:** IMSRG(2) emax 8 by 1.36x (1 GPU) to 1.85x (4 GPUs), emax 10 by 1.72x (4 GPUs), emax 12 about equal (1.01x per flow step), density at emax 8 by 1.45x (8.9 vs 6.1 s per transformation), IMSRG(3) by 1.19x (e3max 6) and 1.02x (e3max 8).
- **Step B (explicit cuBLAS offload) was not implemented**, because the profile says it cannot pay off: level-3 BLAS is 8-22% of CPU samples, so even an infinitely fast GPU with free transfers bounds the speedup at 1.09-1.28x on the same node, far below the 2x a GPU node needs just to tie a CPU node. There is no `IMSRG_USE_GPU` option on the branch and no source change; the default CPU build is unchanged by construction.

## Why: the profile

Share of CPU samples (perf, 49 Hz; perf overhead <1%: emax 6 density 102.5 s with perf vs 102.2 s without). All runs on a GPU node's CPU, no GPU.

| Run | threads | wall s | BLAS (libsci) | imsrg++ own code | libc (memmove, memset, malloc) | libgomp (idle spin) | BLAS-only bound |
|---|---|---|---|---|---|---|---|
| IMSRG(2) + density, emax 6 | 16 | 103 | 8.3% | 43.1% | 3.7% | 44.2% | 1.09x |
| IMSRG(2) ground state, emax 8 | 16 | 409 | 12.0% | 58.3% | 11.0% | 17.5% | 1.14x |
| IMSRG(2) ground state, emax 10 | 16 | 2046 | 16.8% | 54.4% | 25.1% | 3.1% | 1.20x |
| IMSRG(2) ground state, emax 12 | 64 | 5675 | 22.1% | 57.6% | 17.0% | 2.8% | 1.28x |
| IMSRG(3) Minnesota emax 4, e3max_imsrg 6 | 16 | 1500 (cut) | 16.7% | 64.4% | 9.1% | 8.5% | 1.20x |
| IMSRG(3) Minnesota emax 4, e3max_imsrg 8 | 16 | 3000 (cut) | 6.1% | 83.2% | 5.2% | 4.7% | 1.07x |

Hot spots outside BLAS: `Commutator::AddInversePandyaTransformation` (27-36% of samples at emax 8-12; no BLAS), `memmove`/`memset` (copies and zeroing of the Pandya-transformed matrices, 13-25% at emax 10-12), `TwoBodyME::GetTBME_J_norm_twoOps`, `DoPandyaTransformation_SingleChannel_XandY`, index lookups (`GetLocalIndex`, `GetTwoBodyChannelIndex`). For IMSRG(3): `comm233_phss`, `comm333_pph_hhpss`, `ModelSpace::GetSixJ`, 3-body storage access (`GetME_pn_ch`, `AccessME`), `comm223ss`, `comm332_pphhss`.
In the code's own profiler table (clean perf runs), `comm222_phss` (Pandya particle-hole term) is 30-43% of the run and `comm222_pp_hh_221ss` 19-35%; the inverse Pandya transformation alone (no BLAS) is 14-24%. The matrix products are a small part of each.

### The matrix products (calls, sizes)

From an LD_PRELOAD dgemm counter (`tools/gpu-prep/gemm_count.c`; counts and shapes are exact, its timings are not used, see "Measurement notes"):

- IMSRG(2) emax 6 with density (Minnesota, 64 thr): 698,000 dgemm calls, 2.3 TFlop. 98% of the calls are made inside the OpenMP loops over channels, one single-threaded dgemm per channel. Max dimension 64-511 for 71% of calls, 512-1023 for 3%. Most time in 240x480x60, 180x360x84, 212x424x80 (the Pandya product `Xt_bar_ph * [Y_bar_ph | flip]` in `comm222_phss`, inner dimension 2 n_ph is thin) and 56x56x56 (pp/hh ladders in `ConstructScalarMpp_Mhh`).
- IMSRG(2) emax 8 (EM, 16 thr): 301,000 calls, 11.7 TFlop; max dimension up to 1024-2047.
- IMSRG(3) (Minnesota emax 4, e3max_imsrg 6, 16 thr): 9,100 calls in the first 3 flow steps, but 8.0 TFlop; the large ones are m = n = 4,500-5,800 with k = 500-750, all inside OpenMP loops over 3-body channels.

So the products are many, small to mid-sized, thin, and issued concurrently from 16-64 threads; the rest of the work (Pandya recoupling, copies, index lookups, 3-body storage access, six-j lookups) stays on the CPU.

### What NVBLAS spends its time on (nsys, emax 8, 1 GPU, 16 thr, job 63255624)

| Item | Time |
|---|---|
| GPU kernels (cutlass DGEMM on tensor cores, 22,754 offloaded calls) | 0.63 s |
| Host-device copies, 87.6 GB H2D + 47.2 GB D2H | 5.8 s of GPU time |
| CUDA API calls made per offloaded dgemm, summed over threads: cudaHostRegister 414 s, cudaFree 403 s, cudaEventCreate 234 s, cudaMalloc 212 s, cudaStreamCreate 201 s, cudaHostUnregister 126 s | ~1,590 s |
| Wall time of the run: NVBLAS 1 GPU / CPU only | 550 s / 403 s |

**Host-device transfers are not the problem** (5.8 s per 550 s run); per-call pinning, allocation and stream creation are. An explicit offload with persistent device buffers would remove that, but could at most remove the BLAS share: emax 8 403 s -> about 355 s (**estimate**), giving a GPU node 4 runs per 355 s against 8 per 407 s on a CPU node (0.57x).

## How to build and run

```bash
# CPU build (also what runs on GPU nodes); login node, 8 make jobs, ~2.5 min
tools/build-perlmutter-gpu.sh /pscratch/sd/h/heinzm/nat-prep/gpu/builds/cpu

# Recommended use of a GPU node, if at all: 4 CPU-only runs with 16 threads each
#SBATCH -A m5410_g -C gpu -N 1
export OMP_NUM_THREADS=16 OMP_PLACES=cores OMP_PROC_BIND=spread
for i in 1 2 3 4; do srun -n1 -c32 --cpu-bind=cores --exact imsrg++ <args_i> & done; wait

# Step A for reference (slower): NVBLAS drop-in, no rebuild. GPUs MUST be requested.
#SBATCH -A m5410_g -C gpu -N 1 --gpus-per-node=4
export NVBLAS_CONFIG_FILE=tools/gpu-prep/nvblas1.conf    # GPU 0 of the step, tile 2048, CPU fallback libsci_gnu_mp
srun -n1 -c32 --cpu-bind=cores --gpus=1 \
  --export=ALL,LD_PRELOAD=/opt/nvidia/hpc_sdk/Linux_x86_64/26.5/math_libs/13.2/lib64/libnvblas.so imsrg++ <args>
```

- GPU jobs charge `m5410_g`; CPU jobs `m5410`.
- The build script (`tools/build-perlmutter-gpu.sh`) uses pip CMake 4.5, PrgEnv-gnu (g++ 14.3), cray-libsci 26.03 (OpenMP), system GSL, and a header-only Boost CMake shim (`tools/cmake-boost-shim`, needed because CMake 4 has no FindBoost and the project sets CMP0167 NEW). It unloads `craype-accel-nvidia80` for the CPU build so CUDA is not linked in. It writes `BUILDINFO` next to the binary.
- **Pitfall:** without `--gpus-per-node` in sbatch and `--gpus` on srun, NVBLAS logs "No device selected" and returns **wrong results** for the large products (emax 8 Core Energy -154.70 instead of -172.80, job 63250257, discarded). Check `nvblas.log` if NVBLAS is ever used.
- Build check (emax 4 Minnesota, the reference line): **PASS** for the CPU build (job 63246325) and for NVBLAS (job 63251156): EHF -104.7160805, Core Energy -142.649636, OBDM_trace_Z 7.9999999998, R2_p1_IMSRG 53.786476645077.
- NVBLAS vs CPU at larger emax: identical to every printed digit (relative difference < 1e-11, requirement 1e-8): emax 8 E = -172.801372342, R2_p1_IMSRG 35.756515794481 (from the density run), R2_p1_OBDM_trace 35.756515776373; emax 10 E = -173.193509407.

## Tables

All runs: O16, hw 16, HF basis, Magnus, Operators R2_p1,R2_n1. EM 1.8/2.0 **NN-only** (3bme=none) unless marked NN+3N. Times in seconds of wall time.

### IMSRG(2) ground state (compute_obdm=false)

| emax | GPU node CPU, 16 thr alone | 32 thr | 64 thr | GPU node 4 x 16 thr packed (per run) | CPU node 8 x 16 thr packed (per run) | NVBLAS 1 GPU, 16 thr | NVBLAS 4 GPUs, 16 thr | peak RSS (16 thr) | flow steps |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 35.6 | - | - | - | - | - | 38.9 | 0.46 GB | 215 |
| 8 | 403 | 354 | 368 | 405-410 | 406-409 | 550 | 744 | 1.95 GB | 204 |
| 10 | 2040 | - | 1617 | 2062-2075 | 2041-2063 | - | 3513 | 8.1 GB | 199 |
| 12 | - | - | 5675 | 7491-7502 | 7500-7548 | 36.4 s/step vs 35.9 (cut at 3700 s) | - | 28.0 GB (16 thr), 31.5 GB (64 thr) | 197 |

NN+3N (NO2B file, e3max 24, single precision), GPU node CPU, 16 thr: emax 8 302 s (8.2 GB, 104 flow steps), emax 10 1505 s (27.9 GB, 103 steps). The 3N runs need fewer flow steps, and the 3N read and normal ordering are included. The CPU session measured the same O16 NN+3N emax 10 case at 1530 s per run with 8 x 16 threads on a CPU node.

### Density matrix (compute_obdm=true): time per transformation

| emax | transformations | GPU node CPU, 16 thr | GPU node 4 x 16 packed | CPU node 8 x 16 packed | NVBLAS 1 GPU, 16 thr | NVBLAS 4 GPUs, 16 thr |
|---|---|---|---|---|---|---|
| 6 | 100 | 0.66 s (whole run 102 s) | 0.69-0.70 s | 0.67-0.69 s | - | 0.67 s |
| 8 | 190 | 6.12 s (whole run 1567 s) | - | - | 8.87 s (2255 s) | - |
| 10 | 322 | 30.9 s (322 in 9962 s; whole run 12006 s, 8.1 GB) | - | - | - | - |

The time per transformation is (time of the OBDM line - time of the "Computing one-body density matrix" line)/N, from timestamped output. For comparison, the CPU session measured 7.2-7.4 s per transformation at emax 8 (O16 NN+3N, 8 x 16 thr on a CPU node).

### One GPU vs four GPUs, CPU threads, packing (NVBLAS)

| Case | 1 GPU | 4 GPUs |
|---|---|---|
| emax 8 ground state, 16 thr | 550 s | 744 s |
| emax 8 ground state, 64 thr | 569 s | - |
| emax 6 ground state, 16 thr / 64 thr | - | 38.9 s / 61.5 s |
| emax 8, 4 packed runs, 16 thr + 1 GPU each | 600-608 s per run | - |

More GPUs make NVBLAS slower (it splits every product across devices); more CPU threads do not help.

### GPU memory against emax (NVBLAS, peak of nvidia-smi samples every 0.5 s, per GPU)

| Case | Peak GPU memory |
|---|---|
| IMSRG(2) emax 6 | 0.43 GB |
| IMSRG(2) emax 8 | 3.4 GB (1 GPU), 3.9 GB (4 GPUs) |
| IMSRG(2) emax 8, 4 packed runs | 3.4-3.6 GB each |
| IMSRG(2) emax 10 | 4.2 GB (4 GPUs) |
| IMSRG(2) emax 12 | 3.9 GB (1 GPU) |
| Density emax 8 | 3.2 GB |
| IMSRG(3) e3max_imsrg 6 / 8 | 4.8 / 3.3 GB |

NVBLAS works in 2048-wide tiles and allocates per call, so its footprint stays below 5 GB and the 40 GB of an A100 is never reached up to emax 12. For an explicit, untiled offload the operands are also small: the largest measured product (IMSRG(3), 5,844 x 5,844 x 723) needs 0.34 GB for A, B and C together, IMSRG(2) products at emax 8 have dimensions below 2,048 (<0.1 GB). The 40 GB limit is not the constraint for this code up to emax 12 (**estimate** from the shapes).

### Thread count (GPU node CPU, no GPU, one run alone)

| Case | 16 thr | 32 thr | 64 thr |
|---|---|---|---|
| Minnesota emax 6 ground state | 34.7 s | 36.4 s | 43.6 s |
| EM emax 8 ground state | 403 s | 354 s | 368 s |
| EM emax 10 ground state | 2040 s | - | 1617 s |

One run uses a 64-core node poorly (64 threads gain at most 1.26x over 16), so packing 4 x 16 threads gives 3.5x (emax 8) to 3.1x (emax 10) more results per node-hour than one 64-thread run.

## What was not measured or not finished

- **Step B was not implemented** (decision, see above and `DECISIONS.md` 16:50). No `IMSRG_USE_GPU` CMake option exists on the branch.
- Packed NVBLAS runs at emax 10 and 12, NVBLAS at emax 14, and packed density runs at emax 8 and 10 on either node type: not run. Their entries above are marked derived/estimate.
- IMSRG(3) runs did not finish (cut by a time limit at flow step 14-30); comparisons use time per flow step. IMSRG(3) used the Minnesota potential at emax 4. The CPU session reports that EM NN+3N IMSRG(3) segfaults with more than one thread; that was not investigated here.
- Density at emax 10: measured, see table.
- 48Ca and other nuclei: not run; the BLAS share depends on the basis size, so the verdict should carry over (**estimate**).
- Host-device transfer time was separated only for NVBLAS at emax 8 (nsys).
- Why the dgemm counter slows runs 3.7-4.5x even lock-free and built with plain gcc was not found (dgemm itself runs at ~5 GF/s per call under it; likely libsci's threading decision changes when called through the interposer). Its timings are discarded.

## Measurement notes

- Wall time from `date` around `srun`; peak RSS from `/usr/bin/time -v`; GPU memory from `nvidia-smi` every 0.5 s; flow-step and phase times from timestamped stdout (gawk `systime()`).
- Packed runs: `srun --exact -n1 -c32 --cpu-bind=cores`, 16 OpenMP threads each, `OMP_PLACES=cores OMP_PROC_BIND=spread`.
- The first dgemm counter was built with the Cray `cc` wrapper, which linked darshan, MPI and CUDA into it; runs with it were up to 20x slower. Profiles from it are discarded (`config` column in runs.csv says `cc-built;distorted`). The files `data/profiles/dgemm_shapes_*` contain exact call counts and shapes, but their time columns are distorted.
- CPU-node numbers in this report come from my own CPU-node runs with the same binary (jobs 63253273, 63255646, account m5410), and from the CPU session's branch where stated.
- Budget: 24.3 node-hours of 2,000 used (1.2%): 21.5 GPU-node hours (m5410_g) and 2.8 CPU-node hours (m5410); per job in `data/ledger.csv`.
