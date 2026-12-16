# What it would take for IMSRG++ to run faster on Perlmutter GPU nodes

Follow-up to `REPORT.md` (prep session 2), 16 Dec 2026, branch `nat-experiment/prep-gpu`.
Every number is a measurement unless marked **projection** or **derived**. Data: `data/g222_kernels.csv`, `data/g222_cpuflat.csv`,
`data/g222_algebra.csv`, `data/basis_sizes.csv`, `data/runs.csv`, `data/profiles/`. Workloads: O16, EM 1.8/2.0 NN-only, Magnus IMSRG(2), HF basis.
Node types: CPU node = 2x EPYC 7763 (128 cores, 512 GB); GPU node = 1x EPYC 7763 (64 cores, 256 GB) + 4x A100-40GB.

## Verdict

1. **The earlier "no" was about the drop-in, not the hardware.** REPORT.md concluded that GPU nodes cannot pay off because level-3 BLAS is only 8-22% of the run. That bound was correct for NVBLAS but wrong as a statement about GPUs: the expensive part of IMSRG(2), the comm222 commutator (Pandya particle-hole term plus pp/hh ladders, **70-74% of the wall time** at emax 8-12 and for density runs), is mostly index-driven gathers, and those run very well on an A100 once the data are on the device and the index lookups are replaced by flat tables.
2. **Kernel level (measured):** a straight CUDA port of comm222 runs **55-59x faster per call on one A100 than the library on 16 Milan cores** (emax 10-14; 43x at emax 8), with results equal to the library to 1.4-4.8e-15 relative. About 2.2-2.3x of that is better code that would also help the CPU (same algorithm, same tables, 16 cores); about **25x is hardware**, in line with the A100 / 16-core ratios of FP64 peak (~31x) and memory bandwidth (~30x).
3. **Whole runs (measured, offload behind `IMSRG_USE_GPU`, default OFF):** with comm122 + comm222 on the GPU and everything else unchanged on 16 host cores, runs are **2.94x (emax 8), 3.27x (emax 10), 3.28x (emax 12) faster per run** and **3.40x for densities (emax 8)**, with energies, radii and OBDM traces identical to all printed digits. Packed 4 runs per GPU node (one A100 each) against 8 runs per CPU node, the GPU node now delivers **1.47x / 1.63x / 1.64x the ground-state results per node-hour (emax 8/10/12) and 1.70x the densities (emax 8)**. That is a real but modest win, and it is the first configuration in this study where a GPU node beats a CPU node. It is measured against the current CPU code: if the CPU code got the flat-table rewrite (Tier 0, ~1.66x on CPU nodes, **projection**), today's offload would be about break-even per node-hour (~1.0x, **projection**). The lasting advantage needs Tier 2/3.
4. **What limits it now** is everything still on the host: per call, only 23% of the offload time at emax 10 is GPU kernels; the rest is staging and PCIe. Outside the offload, the host spends its time copying, zeroing, adding and norming whole operators (perf at emax 8 with the comm222 offload: 33% memmove, 29% OpenMP idle). Those operations are **29-95x faster on an A100** (measured). Keeping the operators on the device for the whole flow (Tier 3 below) is **projected at ~15-25x per run, i.e. ~7-12x results per node-hour**. That requires a device-resident Operator storage and BCH/Magnus algebra on the device: weeks to months of work, not a drop-in.
5. **Memory is the second constraint.** At emax 14 one two-body operator is 3.9 GB and the Pandya intermediate is 10.6 GB. Host memory already binds at emax 14: a run needs ~80 GB of host memory, so a GPU node (256 GB) holds 2 runs against 4-5 on a CPU node (512 GB), and the per-node-hour gain drops to about break-even (~1.1x, **derived**) even though each run is 2.2x faster. A fully device-resident emax 14 flow does not fit a 40 GB A100 with the current storage scheme; it fits with the memory changes listed in section 6 (or on Perlmutter's 80 GB A100 nodes, not tested).
6. **IMSRG(3) was not ported.** Its cost sits in 3-body index lookups, hash-table 6j lookups, malloc/free and recoupling loops (BLAS 6-17%). A GPU version needs a new dense 3-body channel storage with precomputed recoupling; it is the largest item on the list. The same restructuring would speed the CPU code substantially.

## 1. Where the time goes (library code, 16 threads, CPU node)

From the code's own profiler (`IMSRGProfiler` table at the end of each run; runs in `data/runs.csv`).

| Run | wall s | comm222_phss (Pandya ph) | comm222_pp_hh_221ss (ladders) | comm122ss | other inside commutators | outside commutators |
|---|---|---|---|---|---|---|
| emax 8 ground state | 401 | 40.1% | 29.5% | 4.0% | 11.1% | 15.4% |
| emax 10 ground state | 2036 | 41.6% | 29.5% | 6.2% | 8.9% | 13.8% |
| emax 12 ground state | 7519 | 40.5% | 30.3% | 7.5% | 8.2% | 13.5% |
| emax 10 density (322 transformations) | 12002 | 42.8% | 31.3% | 6.5% | 8.7% | 10.8% |
| emax 10 NN+3N (no2b) ground state | 1502 | 26.7% | 19.0% | 4.0% | 6.3% | 44.1% (HF normal ordering 19.7%, 3N file read 7.4%) |

Within comm222_phss, the inverse Pandya transformation alone is 19-22% of the run and the Z̄ build (forward Pandya + GEMM) 18-21%. "Other inside commutators" is mostly allocating and zeroing the result operator and symmetrizing it; "outside" is the BCH/Magnus operator algebra (copies, sums, norms), setup (file read, HF) and the final operator transformations.

## 2. Why NVBLAS could not help but a port can

- The Z̄ GEMM in the Pandya term is skinny: the inner dimension is 2x the number of hole-containing kets in the channel (on average 2 x 2776 / 156 ≈ 36 at emax 12, against channel dimensions up to 2538), so each call does little arithmetic per byte moved (~9 flop/byte), and NVBLAS pays per-call device setup and PCIe copies for every one of tens of thousands of small calls (REPORT.md, nsys: kernels 0.63 s, copies 5.8 s, ~1,590 thread-seconds of API setup per emax 8 run).
- The other 80-90% of the time is not BLAS: the forward and inverse Pandya transforms are sums over J' with 6j weights of elements fetched through four levels of index lookup (`GetTwoBodyChannelIndex`, `GetLocalIndex`, KetMap, `GetCachedSixJ`). On the CPU this runs at ~0.5 G terms/s on 16 cores (about 80 core cycles per term). On the GPU, with the operators resident and the lookups replaced by flat arrays, the same sums run at ~27 G terms/s.

## 3. Sizes and operation counts per emax (O16 reference)

From the real `ModelSpace` (`g222 <emax> 0 0 stats`; `data/basis_sizes.csv`). "2B operator" is one scalar operator's two-body storage as the code holds it (full square matrix per J,parity,Tz channel). Z̄ is the Pandya intermediate (n_cc x 2n_cc per cross-coupled channel), allocated in every comm222_phss call.

| emax | orbits | channels | largest channel (kets) | 2B operator GB | Z̄ GB | ladder GEMM GFLOP / call | Z̄ GEMM GFLOP / call | inverse Pandya terms / call (M) |
|---|---|---|---|---|---|---|---|---|
| 6 | 56 | 84 | 265 | 0.007 | 0.021 | 0.3 | 0.3 | 3 |
| 8 | 90 | 108 | 648 | 0.056 | 0.155 | 6.3 | 3.0 | 29 |
| 10 | 132 | 132 | 1341 | 0.293 | 0.798 | 68.1 | 18.8 | 180 |
| 12 | 182 | 156 | 2483 | 1.181 | 3.196 | 509.4 | 88.6 | 838 |
| 14 | 240 | 180 | 4234 | 3.942 | 10.631 | 2905.1 | 338.8 | 3185 |

Each step from emax to emax+2 multiplies operator size by 3.3-5x and the ladder GEMM work by 6-11x. The inverse Pandya term count grows like the operator size times the number of J' values.

## 4. Kernel prototype: comm222 on one A100 (`tools/gpu-prep/g222/`)

A standalone benchmark that links the CPU build's static libraries, builds the real `ModelSpace`, fills X (anti-Hermitian) and Y (Hermitian) with random matrix elements of the right symmetry, and runs:
- the library's `Commutator::comm222_phss` + `comm222_pp_hhss` (16 threads);
- **cpuflat**: the GPU algorithm on 16 CPU threads (same flat tables, OpenMP + libsci dgemm), as a control for "better code" vs "better hardware";
- the **CUDA port**: one flat device buffer per operator; forward Pandya as one thread per (ket, ph-bra); Z̄ = X̄·[Ȳ|Ȳ'] with cuBLAS per channel; inverse Pandya as one thread per output element (pull, no atomics); pp/hh ladders as one DGEMM per channel (X·diag(w)·Y). The 6j cache is copied to the device as a dense array (0.15 GB at emax 12).

Every GPU and cpuflat result was compared element by element with the library result (`CHECK ... PASS`, max relative difference 1.4e-15 to 4.8e-15).

Per comm222 call (seconds). "With copies" adds uploading X and Y and downloading Z over PCIe (pageable memory).

| emax | library, 16 cores | cpuflat, 16 cores | A100, resident | PCIe X,Y up + Z down | A100 vs library | A100 vs cpuflat | A100 vs library, with copies | rel. diff |
|---|---|---|---|---|---|---|---|---|
| 8 | 0.168 | 0.127 | 0.0039 | 0.013 | **43x** | 33x | 10.0x | 1.425e-15 |
| 10 | 1.053 | 0.483 | 0.0179 | 0.068 | **59x** | 27x | 12.3x | 1.530e-15 |
| 12 | 4.957 | 2.185 | 0.0855 | 0.254 | **58x** | 26x | 14.6x | 3.709e-15 |
| 14 | 19.588 | 9.088 | 0.3584 | 0.844 | **55x** | 25x | 16.3x | 4.790e-15 |

By phase (seconds per call, cpuflat on 16 cores vs A100):

| emax | phase | cpuflat 16 cores | A100 |
|---|---|---|---|
| 10 | fwd Pandya | 0.0172 | 0.0006 |
| 10 | Z̄ GEMM | 0.0472 | 0.0018 |
| 10 | Z̄ symmetrize | 0.0424 | 0.0019 |
| 10 | inverse Pandya | 0.1717 | 0.0074 |
| 10 | pp/hh ladder (GEMM) | 0.2041 | 0.0062 |
| 12 | fwd Pandya | 0.0456 | 0.0016 |
| 12 | Z̄ GEMM | 0.1951 | 0.0075 |
| 12 | Z̄ symmetrize | 0.1717 | 0.0078 |
| 12 | inverse Pandya | 0.7502 | 0.0311 |
| 12 | pp/hh ladder (GEMM) | 1.0223 | 0.0375 |
| 14 | fwd Pandya | 0.1171 | 0.0037 |
| 14 | Z̄ GEMM | 0.6525 | 0.0263 |
| 14 | Z̄ symmetrize | 0.5757 | 0.0263 |
| 14 | inverse Pandya | 2.6801 | 0.1185 |
| 14 | pp/hh ladder (GEMM) | 5.0626 | 0.1835 |

Achieved rates at emax 14: ladder DGEMMs 2.9 TFLOP in 0.18 s = **15.8 TFLOP/s** (81% of the A100 FP64 tensor-core peak); inverse Pandya 3.19e9 terms in 0.12 s = **27 G terms/s** (cpuflat: 1.2 G terms/s; library: ~0.5 G terms/s at emax 12). The cpuflat ladder runs at 0.57 TFLOP/s on 16 cores (~90% of their peak), so the GEMM part is already near hardware limits on both sides; the gathers are where the library leaves 2-2.5x on the table.

Bandwidth-bound operator algebra, per operation (seconds, library on 16 cores / cuBLAS on one A100; `data/g222_algebra.csv`):

| emax | 2B operator GB | copy | += | Norm() | ratio copy / add / norm |
|---|---|---|---|---|---|
| 8 | 0.056 | 0.0052 / 0.00008 | 0.0038 / 0.00013 | 0.0046 / 0.00009 | 65x / 29x / 51x |
| 10 | 0.293 | 0.0286 / 0.00042 | 0.0223 / 0.00065 | 0.0218 / 0.00027 | 68x / 34x / 81x |
| 12 | 1.181 | 0.1481 / 0.00170 | 0.0892 / 0.00260 | 0.0868 / 0.00095 | 87x / 34x / 91x |
| 14 | 3.942 | 0.3974 / 0.00569 | 0.2977 / 0.00868 | 0.2924 / 0.00307 | 70x / 34x / 95x |

## 5. Integrated offload in imsrg++ (`IMSRG_USE_GPU=ON`)

What was built (`src/CommutatorGPU*.{hh,cc,cu}`, hook in `CommutatorScalarScalar`, CMake option `IMSRG_USE_GPU`, default OFF):
- On the first supported call it builds the flat tables from the ModelSpace and allocates device and pinned host buffers once (0.5-4 s per run).
- Per commutator: copy X and Y two-body (and one-body) parts into pinned buffers, upload, run comm122 + comm222 (incl. the 221 one-body part) on the GPU, download, add into Z. Everything else (other commutator terms, BCH/Magnus, HF, I/O) is unchanged on the host.
- It only engages for scalar operators with particle rank 2 that are Hermitian or anti-Hermitian, outside OpenMP parallel regions; tensor operators, IMSRG(3) and anything else fall back to the CPU code. `IMSRG_GPU=0` disables it at run time.
- **CPU path unchanged:** with the option OFF nothing new is compiled; the disassembly of `Commutator.cc.o` differs from the baseline build only in four `__LINE__` constants (shifted by the inserted lines).
- **Correctness:** build check PASS (EHF, Core, OBDM trace, R2 to all checked digits); emax 8, 10, 12 ground state: same 205 / 200 / 198 flow steps and the same final energy to all 12 printed digits (-172.801372342, -173.193509407, -173.270800979), same radii; emax 8 density: OBDM traces and R2 from the OBDM identical to all printed digits.

Per run (16 host threads + 1 A100 per run; CPU baseline 16 threads):

| Workload | CPU, 16 thr (s) | offload comm222 (s) | offload comm122+comm222 (s) | per-run speedup (comm122+222) |
|---|---|---|---|---|
| emax 8 ground state, single run | 402.8 | 148.3 | 133.5 | 3.02x |
| emax 8 ground state, packed | 407.3 | 153.4 | 138.6 | 2.94x |
| emax 10 ground state, single run | 2040.2 | 731.0 | 603.0 | 3.38x |
| emax 10 ground state, packed | 2052.6 | 755.0 | 628.0 | 3.27x |
| emax 12 ground state, packed | 7515.7 | 2864.8 | 2292.5 | 3.28x |
| density emax 8 (190 transformations) | 1566.7 (single run) | 519.7 (packed) | 460.8 (packed) | 3.40x |
| emax 14 ground state, s per flow step, 32 thr (CPU: 4 packed; GPU: 1 run) | 141.5 | – | 64.7 | 2.19x |

"Packed" = 8 runs per CPU node (`srun --exact -c 32`) or 4 runs per GPU node (`srun --exact -c 32 --gpus=1`), times averaged over the runs. Packing changed per-run times by 0.6-4%.

Results per node-hour (CPU node: 8 packed 16-thread runs; GPU node: 4 packed runs, 16 threads + 1 A100 each; ratio = T_CPU / (2 T_GPU)):

| Workload | CPU node (8 x 16 thr) | GPU node, offload comm222 | GPU node, offload comm122+222 | GPU / CPU |
|---|---|---|---|---|
| emax 8 ground states per node-hour | 70.7 | 93.9 | 103.9 | **1.47x** |
| emax 10 ground states per node-hour | 14.03 | 19.07 | 22.93 | **1.63x** |
| emax 12 ground states per node-hour | 3.83 | 5.03 | 6.28 | **1.64x** |
| emax 8 densities per node-hour | 18.4 **derived** | 27.7 | 31.3 | **1.70x** **derived** |
| emax 14 flow steps per node-hour | 102 (4 runs, 32 thr) | – | 111 (2 runs: host memory) **derived** | **~1.1x** **derived** |

For comparison (REPORT.md): GPU node used CPU-only 0.50x; NVBLAS 0.34x at emax 8. The comm222-only offload gives 1.33x / 1.36x / 1.31x at emax 8 / 10 / 12.

**emax 14** (45-minute cut, compared per flow step, both 32 threads per run): CPU node, 4 packed runs: 141.5 s per step (138-147), 414 s setup, peak host memory 82.5-82.9 GB per run. Offload: 64.7 s per step (2.19x), 412 s setup, 78.8 GB host memory, 23.4 GB on the A100. Host memory, not the GPU, limits the GPU node here: 256 GB holds 2 such runs, so the GPU node delivers about 1.1x the flow steps per node-hour of a CPU node running 4 (**derived**; a CPU node could hold 5, which would make it about break-even). The 3 x 3.9 GB pinned staging buffers per run add to this; halving the host footprint (section 6) would allow 3-4 runs per GPU node.

Where the remaining time goes (emax 10, comm122+comm222 offload, single run, 599 s): offload 154 s (GPU kernels 35 s, packing 52 s, PCIe 40 s, adding into Z 26 s); other commutator code 163 s (allocating, zeroing and symmetrizing Z, norms); BCH/Magnus algebra, setup and transformations 278 s. A perf profile of the offload build at emax 8 (`data/profiles/perf_offload222_em_e8_t16_*.txt`) shows the host time as 33% memmove (operator copies, armadillo gathers), 29% OpenMP spin (serial sections, threads waiting), 10% staging, 3% norms, 3% memset.

## 6. What it would take: tiers, memory changes, commutator changes

Speedups are per run at emax 12 relative to the library on 16 cores; results/node-hour = per-run speedup / 2 (4 GPU runs vs 8 CPU runs per node). Effort estimates are rough, for someone who knows the code.

| Tier | What | Status | Per run, emax 12 | Results/node-h vs CPU node | Effort |
|---|---|---|---|---|---|
| 0 | CPU only: flat index tables for the Pandya transforms and ladders (the cpuflat code) | prototype, not in imsrg++ | ~1.6x **projection** (comm222 2.28x faster, 71% of time) on **both** node types | GPU node CPU-only stays 0.5x | 1-2 weeks |
| 1 | comm222 offload with copies per call | done, measured | 2.62x | 1.31x | done |
| 1b | + comm122 | done, measured | 3.28x | 1.64x (~1.0x against a Tier-0 CPU code, **projection**) | done; hardening for production 1-2 weeks |
| 2 | Keep operators on the device across a BCH expansion (Ω, the nested commutator chain and Z stay resident), port the small commutator terms and Z allocation/symmetrize; host keeps Magnus control and I/O | not started | ~5-8x **projection** (removes staging, PCIe, the per-commutator host work and the sums inside a BCH expansion; Magnus steps, setup and I/O stay on the host) | ~2.5-4x | 3-6 weeks |
| 3 | Device-resident Operator storage; BCH/Magnus algebra, norms and generator on the device; host only for setup and I/O | not started | ~15-25x **projection** | ~7-12x | 2-3 months incl. validation |
| — | IMSRG(3) terms on the GPU | not started | n/a | n/a | 6+ months |

How the projections were made: Tier 2/3 replace the measured host-side times (section 5) by the measured GPU rates for the same operations (comm222 kernels, comm122 kernels, operator algebra at 29-95x), keep setup (~130 s at emax 12) on the host, and add a 1.5-2x allowance on the GPU parts for kernel launches and code paths not measured. Emax 12 example for Tier 2: 2292 s minus staging/PCIe (376 s) minus the per-commutator host work (634 s, to ~16 s) gives ~1300 s (5.8x); also moving the BCH sums (275 s) gives ~1030 s (7.3x). Tier 3: setup 130 s + 1.5-2 x (147 s kernels + ~40 s algebra) = 410-500 s (15-18x); without allowance 317 s (24x). The Tier 3 ceiling is the kernel ratio itself (~55x vs the library, ~25x vs a CPU code with flat tables).

### Memory changes

- **One contiguous buffer per operator** (all channel blocks at fixed offsets) instead of one `arma::mat` per channel. Needed for single-copy transfers, for batched kernels, and for device residency. The offload currently pays a host packing pass for this on every call (52 s of 599 s at emax 10).
- **Hermitian half storage**: every scalar operator in the flow is Hermitian or anti-Hermitian, yet both triangles are stored and kept in sync (`Symmetrize` after every commutator). Packed storage halves operator memory and copy traffic; GEMMs unpack per channel into scratch.
- **Do not materialize Z̄** (2.7x the operator size: 10.6 GB at emax 14): either a push-style inverse Pandya (scatter each Z̄ channel into Z with FP64 atomics as soon as it is computed, one channel of scratch) or batching over J'. The (anti)symmetry of Z̄'s head and tail halves also makes half of it redundant.
- **Fuse the one-body 221 part into the ladder kernel** so that M_pp and M_hh (2 operator copies in the CPU code, 2 more on the GPU) need not be stored; M_hh only needs a thin GEMM (inner dimension = hh kets).
- **Reuse buffers instead of allocating and zeroing operators** in every commutator and BCH term (memset is 1.6-11.6% of CPU samples at emax 8-12, plus the matching page faults).
- Budget for a device-resident flow: ~9 live operators (the solver's own counter) + Z̄ + ladder scratch. At emax 12: ~9 x 1.18 + 3.2 + 2.4 = **16 GB** (fits a 40 GB A100). At emax 14: ~9 x 3.94 + 10.6 + 7.9 = **54 GB** (does not fit); with half storage and no stored Z̄ / M_pp,hh: ~18 GB (fits). Beyond emax 14 the operator would have to be split across GPUs by channel (channels are independent in every IMSRG(2) term except the Pandya recoupling, which mixes them).

### Changes to the commutator implementation

- **Flat precomputed tables** for channel index, local ket index and 6j (done in the prototype). This is what makes the gathers GPU-friendly, and it is also where the 2.2x CPU gain comes from.
- **Pandya recoupling as dense contractions.** The code's own TODO ("for a set of one-body channels a,b the J coupling stuff should all be the same") points the way: in a layout blocked by one-body channels (l, j, tz) with the radial quantum numbers contiguous, the forward and inverse Pandya transforms become small dense matrix products of a 6j matrix (J x J') with blocks of radial indices. That replaces random gathers by streaming access plus tensor-core DGEMM, and removes the index arithmetic on both CPU and GPU. It is the natural next step after Tier 2 if comm222 kernels become the bottleneck again.
- **Grouped GEMMs across channels** (cuBLAS grouped batched GEMM) so that small channels at emax <= 8 fill the GPU (at emax 8 the GPU kernel ratio drops to 43x, at emax 6 to 11x).
- **Chain the BCH series on the device**: in Magnus, Ω is reused for every nested commutator of a step; keeping it resident removes one of the two uploads per call.
- **IMSRG(3)**: the perf profiles (Minnesota emax 4, e3max_imsrg 6 / 8; `data/profiles/perf_min_e4_imsrg3_*`) show `GetSixJ` hash lookups 9.5 / 10.6%, 3-body storage access and recoupling helpers (`GetLocalIndex`, `GetME_pn_ch`, `AccessME`, `IsKetValid`, `RecouplingCoefficient`, ...) 13 / 22%, malloc/free 7 / 4%, the `comm233_phss` and `comm333_pph_hhpss` loops 20 / 31%, dgemm 16 / 6%. A GPU version needs dense 3-body channel blocks with precomputed recoupling (6j/9j) matrices so that comm223/232/233/332/333 become batched GEMMs plus gathers like comm222 here. Removing the hash lookups and allocations is a CPU win first.

## 7. Recommendation

1. **If GPU hours are available, use the `IMSRG_USE_GPU=ON` build for NN-only IMSRG(2) ground states and densities at emax 8-12** (4 runs per GPU node, `srun --exact -c 32 --gpus=1`, `OMP_NUM_THREADS=16`): 1.5-1.7x the results per node-hour of a CPU node, identical results. Not at emax 14 (host memory: ~1.1x) and not for NN+3N runs (setup-dominated: ~0.9x **projection**). CPU nodes remain fine; the gain does not justify moving work from CPU to GPU allocations by itself, and it would vanish against an optimized CPU code (Tier 0).
2. **Best next investment: Tier 0 + Tier 2.** Flat tables help every CPU run (~1.6x **projection**), and keeping operators resident across a BCH expansion removes the staging/PCIe cost that is now ~75% of the offload time. Tier 3 is where the large factor (~7-12x per node-hour **projection**) is, but it is a rewrite of the Operator storage.
3. Before any IMSRG(3) GPU work, restructure its CPU code (dense 3-body blocks, no hash lookups or allocations in inner loops); that is a prerequisite for the GPU and a gain on its own.

## 8. Not measured / caveats

- **emax 14** runs were cut at 45 minutes (16 and 35 flow steps) and compared per flow step; the GPU run was alone on its node while the CPU runs were 4-packed. No 16-thread emax 14 configuration was run.
- **Density** CPU baseline is a single 16-thread run (1567 s); its per-node-hour figure assumes 8 packed runs at the same speed (packing changed per-run time by 1-4% in every packed test).
- **NN+3N**: all offload runs used the NN-only interaction. With 3N forces (no2b) at emax 10, HF normal ordering and reading the 3N file are 44% of the run and stay on the CPU; with the measured ~10x effective speedup of the offloaded terms, such a run would gain only ~1.8x per run, i.e. ~0.9x per node-hour (**projection**). For 3N workloads the setup would have to move too, or the GPU is not worth it.
- **IMSRG(3)** commutators always run on the CPU (the offload declines Z with particle rank 3).
- Only O16, Magnus, HF basis, 16-thread runs (32 at emax 14). The 80 GB A100 nodes were not tested.
- Tier 0, 2 and 3 numbers are **projections** from measured component times, not measured end to end.
- The offload does not overlap staging, transfers and kernels; doing so would recover part of the ~75% of the offload time spent outside kernels without a redesign.
- GPU node-hours come from a separate allocation (m5410_g); this study compares node-hours one to one, as the brief asks. Energy use was not measured.

## Reproduce

- Kernel benchmark: `tools/gpu-prep/g222/build.sh`, then `g222 <emax> <gpu_reps> <cpu_reps> [all|stats|cpu|cpuflat|algebra]` (jobs: `job_g222dbg.sh`, `job_g222big.sh`, `job_g222flat.sh`, `job_g222alg.sh`, `job_g222stats.sh`); collect with `tools/gpu-prep/collect_g222.py <runs> experiment/prep/gpu/data`.
- Offload build: `tools/build-perlmutter-gpu.sh <dir> -DIMSRG_USE_GPU=ON -DIMSRG_CUBLAS_LIBRARY=/opt/nvidia/hpc_sdk/Linux_x86_64/26.5/math_libs/13.2/lib64/libcublas.so`; runs: `job_gpuB2.sh`, `job_gB2pack810.sh`, `job_gB2pack12.sh`, `job_e14gpu2.sh`, `job_e14cpu.sh` (comm222-only variant: `job_gpuB1.sh`, `job_gBpack*.sh`); collect with `tools/gpu-prep/collect.py`.
