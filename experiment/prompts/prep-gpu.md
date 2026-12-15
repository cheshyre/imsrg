Preparation session 2 of 3: quick GPU port of the IMSRG code on Perlmutter
==========================================================================

You are working for Matthias Heinz on NERSC Perlmutter (project m5410). Nobody is watching this session. Do not ask questions: decide, and log each decision with its reason in `experiment/prep/gpu/DECISIONS.md`.

## Why this matters

On December 18 a 10-day unsupervised study starts on Perlmutter. It runs IMSRG(2) ground states at emax = 6 to 14, hundreds of Magnus operator transformations per one-body density matrix (`compute_obdm=true`), and IMSRG(3) in small three-body spaces. The code is CPU-only today. Perlmutter's GPU nodes (one 64-core CPU, four A100 GPUs, 256 GB) come from a separate allocation, so the question is practical: **does a quick adjustment make a GPU node deliver more results per node-hour than a CPU node (128 cores, 512 GB), and for which workloads?** A clear "no, and here is why" is a useful result. Do not oversell a small gain.

This is a quick port, not a rewrite. The code must keep running on CPUs exactly as before.

## Hard rules

1. **Deadline.** Perlmutter maintenance starts December 16, 2026 at 23:00 JST (14:00 UTC, 06:00 PST). Push your final report by 22:00 JST (13:00 UTC). Do not submit a job whose time limit ends after 13:30 UTC on December 16: Slurm will not start it.
2. **Login node.** At most 8 cores and under 16 GB there. Everything else runs as batch or interactive jobs. GPU jobs charge the GPU allocation; check which account name that needs (often the project name with `_g` appended) before the first submission.
3. **Budget.** At most 2,000 node-hours in total, GPU and CPU nodes together. Keep a ledger in `experiment/prep/gpu/data/ledger.csv` and stop submitting at 90%.
4. **Job names.** Every job name starts with `prep-gpu-`. Two other sessions run under the same user: never cancel, hold, or modify a job that lacks your prefix.
5. **Git.** You are in a clone of cheshyre/imsrg on branch `nat-experiment/main`. Create branch `nat-experiment/prep-gpu` and push only that branch. Never push or change any other branch, and never force-push. Keep commits small, one change each.
6. **Files.** Write only inside this clone and `/pscratch/sd/h/heinzm/nat-prep/gpu/`. Delete nothing outside them.
7. **CPU path.** The default build (no GPU option) must produce the same binary behavior as before your changes. Every source change sits behind a CMake option that is off by default.
8. **Record.** Keep `experiment/prep/gpu/STATUS.md` current (done, running, next; at most 10 lines). Commit and push at least every 2 hours, so results survive if this session stops.

## Keep yourself going

Schedule yourself a recurring check-in every 30 minutes in this session, before anything else. It lets you pick up finished batch jobs without polling, and it restarts the work by itself after a pause, for example a usage limit. At each check-in, read `STATUS.md`, continue where it says, and update it.

## Build notes

- The build is CMake in `src/`, target `imsrg++`. It needs CMake 3.30 or newer (`pip install --user cmake` works), GSL, Boost headers, and BLAS/LAPACK. Armadillo is bundled.
- Configure with `-DIMSRG_BUILD_PYTHON_BINDINGS=OFF -DCMAKE_BUILD_TYPE=Release`. If linking fails with undefined zlib symbols, add `-DCMAKE_CXX_STANDARD_LIBRARIES=-lz`.
- If branch `nat-experiment/prep-cpu` exists on the remote, read its `tools/build-perlmutter.sh` and `experiment/prep/cpu/REPORT.md` and reuse the CPU build recipe and CPU timings from there instead of repeating them.

## Check every build, CPU and GPU

```
imsrg++ 2bme=Minnesota fmt2=schematic emax=4 hw=20 A=16 reference=O16 valence_space=O16 \
  method=magnus basis=HF Operators=R2_p1,R2_n1 compute_obdm=true intfile=chk flowfile=chk_flow
```

Reference values: `EHF = -104.7160805`, `Core Energy = -142.649636`, `OBDM_trace_Z: 7.9999999998`, `R2_p1_IMSRG: 53.786476645`. Energies must agree within 1e-5 MeV, and GPU and CPU builds must agree with each other within 1e-8 relative on a larger case (emax = 8). A build that fails is not used.

## Inputs

Matrix elements are in `/pscratch/sd/h/heinzm/MEs/1820_EM_magic` (the 1.8/2.0 EM interaction); treat that directory as read-only.

**The files are still being transferred when you start** and may be missing or incomplete for about the first hour. Do not wait idle and do not read a partial file:

- Start with the work that needs no matrix elements: the build, the build check, and reading documentation.
- Check the directory every 10 minutes. A file is ready when its size has not changed for 5 minutes and it passes its check: the three-nucleon file has exactly 51,715,949,000 bytes, and the two-body file passes `gzip -t`.
- If a file is still not ready 2 hours after you started, go on without it (two-body only, or the Minnesota potential) and say in the report which runs used which input.

For tests, the two-body file alone is enough:

```
2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz
fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=none
```

- The file limits and `hw` come from the file name. `hw` must be 16; `emax` of the calculation can be anything up to 16. The code adds the relative kinetic energy itself.
- A full run line: the parameters above plus `emax=8 A=16 reference=O16 valence_space=O16 basis=HF method=magnus Operators=R2_p1,R2_n1 compute_obdm=true intfile=<name> flowfile=<name>`.
- Without the three-nucleon file below this is an NN-only Hamiltonian: fine for quick tests, not for physics. Say in the report which runs were NN-only.
- To include the three-nucleon force (use it wherever the result should be realistic), add:

  ```
  3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin
  3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 e3max=24 no2b_precision=single
  ```

  The file is single precision, so `no2b_precision=single` is correct; the code does not detect a mismatch, so do not change it. `e3max` can be lowered to save memory; the code default of 12 is too small for production. With the two-body file, `emax` stays at 16 or below.
- The Minnesota potential is only for the build check above.

## Steps, in order

1. **Baseline.** Build the CPU code on a GPU node, pass the check, and time IMSRG(2) at emax = 8 and 10 with 64 threads.
2. **Profile before changing anything.** Find where the time goes for IMSRG(2) at emax = 8 and 10, for the density evaluation, and for one small IMSRG(3) run: the share spent in level-3 BLAS (matrix products), the matrix sizes, and the call counts. Use the profiler table the code prints, plus a sampling profiler or a small interposed counter on the matrix-product routine. Note that the code calls BLAS from inside OpenMP loops over channels.
3. **Step A, no source changes.** Try a drop-in GPU BLAS that intercepts level-3 calls and falls back to the CPU for small matrices (for example NVBLAS on top of cuBLAS). Measure it.
4. **Step B, only if the profile says it can pay off.** Offload the one to three hottest matrix-product sites explicitly (cuBLAS, cuBLASXt, or MAGMA) behind a CMake option `IMSRG_USE_GPU` that is off by default, with a size threshold below which the CPU path is used. No refactoring beyond those sites.
5. **Stop rule.** Leave at least the last 4 hours before the deadline for measurements and the report. An unfinished Step B is reported as unfinished and stays on the branch.

## What to characterize

For the best GPU configuration, and for the CPU baseline beside it:

- Wall time for IMSRG(2) at emax = 8, 10, and 12, and time per density transformation at emax = 8 and 10.
- One GPU against four GPUs, and the effect of the number of CPU threads.
- GPU memory use against emax, and where the 40 GB limit of an A100 is reached.
- Time lost to host-device transfers, if you can separate it.
- Packing: four runs on one GPU node with one GPU and 16 cores each.
- **The deciding number:** results per node-hour on a GPU node against a CPU node, for each workload.

## What to deliver

In `experiment/prep/gpu/`, committed and pushed:

- `REPORT.md`. Start with the verdict per workload (use GPU nodes, or not) and the number behind it. Then how to build and run the GPU version, the profile, the tables, and what was not measured or not finished.
- `data/*.csv` with one row per run: build, configuration, nucleus, emax, threads, GPUs, wall time, peak memory, GPU memory, job id.
- `summary.json` with the verdicts and the recommended settings.

When everything is pushed, print a summary of at most 10 lines: the verdict first, then what is missing.
