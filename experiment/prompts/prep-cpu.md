Preparation session 1 of 3: CPU performance of the IMSRG code on Perlmutter
===========================================================================

You are working for Matthias Heinz on NERSC Perlmutter (project m5410). Nobody is watching this session. Do not ask questions: decide, and log each decision with its reason in `experiment/prep/cpu/DECISIONS.md`.

## Why this matters

On December 18 a 10-day unsupervised study starts on Perlmutter. It compares natural orbitals built from the MP2 density with natural orbitals built from the IMSRG(2) one-body density, and tests them in IMSRG(3). Its run list is currently sized with guessed timings and memory. Your measurements replace those guesses, so every number you report must be a measurement, with units, and anything you did not measure must be labeled as an estimate.

The workloads of the study, in order of importance for you:

1. IMSRG(2) ground states at emax = 6 to 14 (closed-shell nuclei such as 16O, 40Ca, 48Ca).
2. One-body density matrix evaluation (`compute_obdm=true`): one Magnus transformation per density-matrix element, 190 at emax = 8, 322 at emax = 10, 504 at emax = 12.
3. HF plus MP2 natural orbitals built at emax = 12 to 16, then truncated (`basis=NAT`, `emax_imsrg=...`).
4. IMSRG(3) in small three-body spaces, and perturbative triples.

## Hard rules

1. **Deadline.** Perlmutter maintenance starts December 16, 2026 at 23:00 JST (14:00 UTC, 06:00 PST). Push your final report by 22:00 JST (13:00 UTC). Do not submit a job whose time limit ends after 13:30 UTC on December 16: Slurm will not start it.
2. **Login node.** At most 8 cores and under 16 GB there. Everything else runs as batch jobs with `-A m5410 -C cpu`.
3. **Budget.** At most 2,000 CPU node-hours in total. Keep a ledger in `experiment/prep/cpu/data/ledger.csv` and stop submitting at 90%.
4. **Job names.** Every job name starts with `prep-cpu-`. Two other sessions run under the same user: never cancel, hold, or modify a job that lacks your prefix.
5. **Git.** You are in a clone of cheshyre/imsrg on branch `nat-experiment/main`. Create branch `nat-experiment/prep-cpu` and push only that branch. Never push or change any other branch, and never force-push.
6. **Files.** Write only inside this clone and `/pscratch/sd/h/heinzm/nat-prep/cpu/`. Delete nothing outside them.
7. **Code.** Do not change the physics code. Build scripts, job scripts, and analysis scripts are fine.
8. **Record.** Keep `experiment/prep/cpu/STATUS.md` current (done, running, next; at most 10 lines). Commit and push at least every 2 hours, so results survive if this session stops.

## Keep yourself going

Schedule yourself a recurring check-in every 30 minutes in this session, before anything else. It lets you pick up finished batch jobs without polling, and it restarts the work by itself after a pause, for example a usage limit. At each check-in, read `STATUS.md`, continue where it says, and update it.

## Build notes

- The build is CMake in `src/`, target `imsrg++`. It needs CMake 3.30 or newer (`pip install --user cmake` works), GSL, Boost headers, and BLAS/LAPACK. Armadillo is bundled.
- Configure with `-DIMSRG_BUILD_PYTHON_BINDINGS=OFF -DCMAKE_BUILD_TYPE=Release`. If linking fails with undefined zlib symbols, add `-DCMAKE_CXX_STANDARD_LIBRARIES=-lz`.
- Record the modules, compiler, flags, and commit of every build in a `BUILDINFO` file next to the binary. Save the working recipe as `tools/build-perlmutter.sh`.

## Check every build before timing it

Run this and compare with the reference values (from a small Linux build of the same commit):

```
imsrg++ 2bme=Minnesota fmt2=schematic emax=4 hw=20 A=16 reference=O16 valence_space=O16 \
  method=magnus basis=HF Operators=R2_p1,R2_n1 compute_obdm=true intfile=chk flowfile=chk_flow
```

- `EHF = -104.7160805`
- `Core Energy = -142.649636`
- `OBDM_trace_Z: 7.9999999998` and `OBDM_trace_N: 7.9999999998`
- `R2_p1_IMSRG: 53.786476645`, and the printed difference to `R2_p1_OBDM_trace` below 1e-7

Energies must agree within 1e-5 MeV. A build that fails this check is not used.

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

## What to measure

For every run record wall time, peak memory (`sacct` MaxRSS or `/usr/bin/time -v`), and the profiler table the code prints at the end. Work in this order and drop from the end if time runs short.

1. **Build choice.** Two or three builds that differ in BLAS library and optimization flags (for example Cray LibSci, OpenBLAS, AOCL; `-O3 -march=znver3`). Pick the fastest on one IMSRG(2) run at emax = 10 and use it for everything else.
2. **IMSRG(2) against emax.** emax = 6, 8, 10, 12, and 14 if memory and the deadline allow, for two nuclei, on a full node.
3. **Density evaluation.** Time per transformation with `compute_obdm=true` at emax = 6, 8, 10, and 12 if feasible, and the resulting total for the full density.
4. **Thread scaling.** At emax = 10: 8, 16, 32, 64, and 128 threads, with at least two binding settings. Report the NUMA layout of the node.
5. **Packing.** Throughput in runs per node-hour for 1 run with 128 threads, 2 with 64, 4 with 32, and 8 with 16 on one node, at emax = 8 and 10.
6. **Basis construction.** HF plus MP2 natural orbitals at emax = 12, 14, and 16 with truncation to `emax_imsrg` = 8 and 10.
7. **IMSRG(3).** The smallest meaningful runs for 16O: time and memory against the three-body truncations (`emax_3body_imsrg`, `e3max_imsrg`), plus `perturbative_triples=true`.

## What to deliver

In `experiment/prep/cpu/`, committed and pushed:

- `REPORT.md`. Start with the recommended build and the recommended job shape (cores, memory, wall time with a 1.5 times margin) for each workload. Then the tables, with a fitted scaling exponent in emax where you have three or more points. End with what was not measured.
- `data/*.csv` with one row per run: build, nucleus, interaction, emax, threads, wall time, peak memory, job id.
- `summary.json` with the recommended settings in machine-readable form.

When everything is pushed, print a summary of at most 10 lines: the recommended settings first, then what is missing.
