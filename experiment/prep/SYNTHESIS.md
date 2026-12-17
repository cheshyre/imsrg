# Preparation sessions: synthesis (Dec 16, 2026)

Sources: `experiment/prep/cpu/REPORT.md`, `experiment/prep/gpu/REPORT.md` + `GPU_ANALYSIS.md`, `experiment/prep/queue/REPORT.md` + `queue_policy.json`.
All three branches (`nat-experiment/prep-cpu`, `prep-gpu`, `prep-queue`) are merged into `nat-experiment/main`.
Every number is measured by the sessions on Perlmutter unless marked **derived**, **projection**, or **hypothesis**.
Interaction: 1.8/2.0 (EM) NN+3N (NO2B file, e3max 24, single precision), hw = 16 MeV, unless stated.

## Five results that change the study plan

1. **Pack narrow runs; never give one run a whole node.** IMSRG(2) stops scaling at 16-32 threads. Packed runs deliver 7-10x the results per node-hour.
2. **Densities are the main IMSRG(2)-level cost, and emax 14 densities are out of reach.** emax 10: 4-8 h per nucleus. emax 12: 22-33 h (**derived**), one job of more than 24 h with no restart point.
3. **IMSRG(3) did not run with the realistic input on Perlmutter.** Crash with 2 or more threads, and the truncations did not bound memory. Q3 is blocked until this is resolved. Perturbative triples work and are cheap.
4. **The GPU offload (`IMSRG_USE_GPU`, default OFF) is worth using for densities.** 3.4x faster per density run, results identical to all printed digits (measured NN-only, emax 8). The GPU allocation is about 5x larger than the CPU one.
5. **The CPU allocation is small:** about 3,300 CPU node-hours left in m5410 (shared with the project), about 18,600 GPU node-hours in m5410_g. "2,000 node-hours per thread" for 7 threads does not fit on CPU nodes.

## Build

- Recommended CPU build: `tools/build-perlmutter.sh libsci-zen3` (PrgEnv-gnu 8.7.0, g++ 14.3, cray-libsci 26.03.0, `-O3 -DNDEBUG -march=znver3`, CMake 3.30.2, header-only Boost shim). Passes the build check.
- BLAS choice does not matter (1114 s vs 1115 s vs 1130 s).
- GPU build: `tools/build-perlmutter-gpu.sh <dir> -DIMSRG_USE_GPU=ON -DIMSRG_CUBLAS_LIBRARY=/opt/nvidia/hpc_sdk/Linux_x86_64/26.5/math_libs/13.2/lib64/libcublas.so`. With the option OFF the compiled CPU objects are unchanged (session check: disassembly differs only in `__LINE__` constants).
- Build check after the merge (my workspace, default CPU build, 2 threads): EHF -104.7160805, Core Energy -142.649636, OBDM_trace_Z 7.9999999998, R2_p1_IMSRG 53.786476645077. **Pass** (same as the reference).

## Cost table (CPU node, packed)

| Workload | Layout per CPU node | Wall per run | Peak memory per run | Node-hours per run |
|---|---|---|---|---|
| IMSRG(2), emax 8 | 16 x 8 threads | about 7 min | 8.3 GB | 0.008 |
| IMSRG(2), emax 10 | 16 x 8 threads | about 42 min | 27.9 GB | 0.044 |
| IMSRG(2), emax 12 | 8 x 16 threads | about 1.6 h | 57.3 GB | 0.20 |
| IMSRG(2), emax 14 | 4 x 32 threads (**derived**) | 4.3 h at 128 threads | 119-144 GB | about 1.1-1.5 (**derived**) |
| NAT 14 -> 10 + IMSRG(2) | 4 x 32 threads | 54 min | 85 GB | 0.22 |
| NAT 16 -> 10 + IMSRG(2) | 4 x 32 threads | 83 min | 105 GB | 0.35 |
| Density, 16O emax 8 (190 transformations) | 8 x 16 threads | 28 min | 8 GB | 0.06 |
| Density, 16O emax 10 (322) | 8 x 16 threads | 4.7 h | 28 GB | 0.58 |
| Density, 48Ca emax 10 | 1 x 128 measured: 8.0 h | | 28 GB | about 1.2 (**derived**) |
| Density, 16O emax 12 (504) | 4 x 32 or 8 x 16 threads (**estimate**) | 22 h at 128 threads (**derived**, 504 x 156 s); 26-33 h packed (**derived**) | 57-63 GB | about 3-8 (**derived**) |
| Density, emax 14 (744) | not feasible | 778 s per transformation at 128 threads | 119 GB | - |
| Perturbative triples | adds 2.6 / 21.5 / 144 s at emax 6 / 8 / 10 | | | negligible |

- 48Ca costs about 2x per density transformation and 3-8% more for IMSRG(2).
- Memory is deterministic; packing to about 90% of 503 GB is safe.
- Slurm time limits must be written `HH:MM:SS` (`HH:MM` is read as `MM:SS`; this cost the CPU session about 2 node-hours).

## GPU

- NVBLAS drop-in: slower in every case. Not used.
- GPU node used as a CPU node: 0.50x a CPU node per node-hour (half the cores). Only as overflow.
- Offload of comm122 + comm222 (`IMSRG_USE_GPU=ON`), 16 host threads + 1 A100 per run, 4 runs per GPU node:

| Workload (16O, NN-only) | CPU 16 threads | Offload | Per run | Results per node-hour vs CPU node |
|---|---|---|---|---|
| Ground state emax 8 | 407 s | 139 s | 2.94x | 1.47x |
| Ground state emax 10 | 2053 s | 628 s | 3.27x | 1.63x |
| Ground state emax 12 | 7516 s | 2293 s | 3.28x | 1.64x |
| Density emax 8 | 1567 s | 461 s | 3.40x | 1.70x (**derived**) |
| Ground state emax 14, per flow step | 141.5 s | 64.7 s | 2.19x | about 1.1x (**derived**, host memory) |

- Energies, radii, and OBDM traces identical to all printed digits.
- Not measured: offload with NN+3N input, offload density runs at emax 10 and 12, nuclei other than 16O.
- NN+3N ground states: setup (3N read + normal ordering, 44% of the run at emax 10) stays on the CPU, so about 0.9x per node-hour (**projection**). Do not use GPU nodes for those.
- NN+3N densities: the setup is a small part of a density run, so the gain should be close to the NN-only one (**projection**; validate on day 1 with one emax 8 density against the CPU digits).
- IMSRG(3) is not offloaded.

## Queue

- Driver: `scrontab` in the cron QOS works for a multi-day driver (44 of 44 runs, no gap). **Required:** `unset ${!SLURM_@}` before every `sbatch` (otherwise the child's first `srun` dies). `tools/queue/cron_wrap.sh` does this.
- Editing the scrontab resubmits every entry. After a maintenance, entries can show `#DISABLED` and must be re-enabled by hand.
- Workflow QOS: not available and not needed. Dropped from the plan.
- Dependencies: always add `--kill-on-invalid-dep=yes`. `singleton` chaining works. `--test-only` and `squeue --start` estimates are useless.
- Keep fewer than 100 pending jobs per user (backfill considers at most 100).
- Job shapes: short runs as bundles of 16 on one full CPU node in `regular` (45% cheaper than `shared`); 1-8 h runs packed two or more per node; 24-48 h jobs submitted early, or split into chained pieces of 24 h or less.
- Expected waits for full CPU nodes in the study window (history, per-user median): about 15 min in the 2025 holidays, about 1 h in early December 2026, 0.5-2.5 h in the 48 h after a maintenance. GPU shared: minutes. GPU regular full nodes: hours to days, avoid.
- No job may cross the next maintenance (Jan 11, 2027 06:00 PST); this is after the study.
- Open checks after the Dec 16 maintenance: the two survival jobs (`prep-q-mech-survive-*`), `scrontab -l | grep DISABLED`, whether the holiday QOS opened.
- All probes ran in the 24 h before a maintenance (drain); the waits measured are shorter than normal. Limits and mechanics transfer.

## IMSRG(3) status

Perlmutter (CPU session, build `libsci-zen3`, EM NN+3N NO2B input, `IMSRG3=true` without `imsrg3_n7`):
- 16O emax 4: segfault (signal 11) in the first `comm233_pp_hhss` call at 2, 4, 8, 16, and 128 threads for every truncation tried. 1 thread proceeds (first flow step after 258 s).
- 16O emax 6: 434 GB in the first comm233 call at 8 threads; out of memory at 32 and 128 threads, for all (emax_3body_imsrg, e3max_imsrg) tried.

Perlmutter (GPU session, its own CPU build, Minnesota emax 4, `IMSRG3=true e3max_imsrg=6` or `8`, 16 threads): **runs** (24-30 flow steps, 59-205 s per step, cut by the time limit).

My workspace (default build, GCC + OpenBLAS, 2 threads, 16O, Minnesota, Dec 16):
- `IMSRG3=true imsrg3_n7=true`, emax 2, and emax 3 with `emax_3body_imsrg=2`: finish, Core Energy -82.995994 and -127.588689. **Pass.**
- Same emax 3 run with a zero NO2B 3N file as input (`3bme_type=no2b`): finishes at 2 threads and at 1 thread with the same Core Energy -127.588689. **Pass.**
- Same with `e3max=24`: finishes, same energy. **Pass.**
- Full IMSRG(3) (no `imsrg3_n7`) at emax 2-3: no crash, did not finish within 120-240 s.
- emax 4 with `emax_3body_imsrg=2 e3max_imsrg=6`: killed for lack of memory in my 7 GB workspace in the first `comm233_pp_hh` call. Consistent with the truncation not bounding memory.

Reading:
- The crash is **not** reproduced by "NO2B input + threads" or by "large e3max" alone. Remaining candidates (**hypothesis**): the `libsci-zen3` build (flags or library), or the size at emax 4. The GPU session's build ran IMSRG(3) with 16 threads on the same machine, which points at the build or the input, not at the code path in general.
- The CPU session ran the full IMSRG(3). The thesis calculations used IMSRG(3)-N7 (`imsrg3_n7=true`). N7 skips the most expensive terms.
- First actions: rerun the crashing case with the GPU session's CPU build, with `imsrg3_n7=true`, and with `OMP_STACKSIZE=1G`. Each is a 1-minute job.
- Update Dec 17: `imsrg3_n7=true` never calls `comm233_pp_hhss`, the routine of both the crash and the 434 GB allocation. The parameter analysis is in `experiment/knowledge/imsrg3-n7-recipe.md`. A Perlmutter test with the real input is Part E of `experiment/prompts/prep-e8.md`.

## Budget facts

- m5410 (CPU): about 3,444 node-hours on Dec 15; the three sessions used about 135 CPU node-hours. About 3,300 left, shared with other project members.
- m5410_g (GPU): about 18,758 node-hours on Dec 15; about 110 used.
- Estimate for the IMSRG(2)-level part of the study (Q1, Q2, Q4, Q5a; **derived** from the cost table): about 500 CPU node-hours, of which densities are the largest part. IMSRG(3) cost is unknown.

## Merge notes

- No file overlaps between the three branches. Source changes: only the GPU offload (`src/CommutatorGPU*`, a guarded hook in `src/Commutator.cc`, an option in `src/CMakeLists.txt`).
- Removed committed `tools/queue/__pycache__/*.pyc`; added `__pycache__/` and `*.pyc` to `.gitignore`.
- Three Boost shim copies exist (`tools/cmake/boost-shim`, `tools/cmake-boost-shim`, `tools/queue/boost-shim`); each build script uses its own. Left as is; unify when the framework's build tool is written.

## Not verified

- Nothing in this synthesis was rerun on Perlmutter by me; Perlmutter numbers are the sessions' numbers.
- The IMSRG(3) crash cause is open.
- GPU offload with NN+3N input and for densities above emax 8 is unmeasured.
- 24-48 h jobs were never run (maintenance reservation).
