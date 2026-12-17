Preparation session 4: emax = 8 efficiency and queue check after the maintenance
================================================================================

Start now: run `date -u`, write it as the start time into `experiment/prep/e8/STATUS.md`, then do Part A.

You are working for Matthias Heinz on NERSC Perlmutter (project m5410, GPU account m5410_g). Nobody is watching. Do not ask questions: decide, and log each decision with its reason in `experiment/prep/e8/DECISIONS.md`.

## Why

A 10-day unsupervised study starts on December 18. Its most numerous jobs work at emax = 8: IMSRG(2) in a natural-orbital basis truncated to emax = 8, and one-body densities at emax = 8. This session finds the cheapest way to run those jobs on CPU and GPU nodes, and measures queue waits in normal operation. Earlier results are in `experiment/prep/SYNTHESIS.md`; read it first (5 minutes) and do not repeat what it already measured.

## Hard rules

1. **Time box.** 3.5 hours from the start time for measurements. Final report pushed at 4 hours. Unfinished parts are reported as unfinished.
2. **Budget.** At most 60 node-hours, CPU and GPU together. Ledger in `experiment/prep/e8/data/ledger.csv`.
3. **Login node.** At most 8 cores and under 16 GB there.
4. **Job names** start with `prep-e8-`. Never cancel, hold, or change a job without that prefix. Never use the debug, debug_preempt, premium, or overrun QOS. Do not edit the scrontab.
5. **Time limits** are written `HH:MM:SS`.
6. **Git.** You are in a clone of cheshyre/imsrg on `nat-experiment/main`. Create `nat-experiment/prep-e8` and push only that branch. No force-push.
7. **Files.** Write only inside this clone and `/pscratch/sd/h/heinzm/nat-prep/e8/`. Everything else is read-only.
8. **Record.** Keep `STATUS.md` current (done, running, next; at most 10 lines). Commit and push every 45 minutes.
9. **Check-ins.** Schedule yourself a recurring check-in every 20 minutes before anything else. At each one: read `STATUS.md`, collect finished jobs, continue.

## Binaries

Reuse existing builds if they pass the build check; otherwise rebuild into `/pscratch/sd/h/heinzm/nat-prep/e8/builds/`.

- CPU: `/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++` (recipe: `tools/build-perlmutter.sh libsci-zen3`).
- GPU offload: the build described in `experiment/prep/gpu/REPORT.md` (recipe: `tools/build-perlmutter-gpu.sh <dir> -DIMSRG_USE_GPU=ON -DIMSRG_CUBLAS_LIBRARY=...`). GPU jobs need `--gpus-per-node` on sbatch and `--gpus` on srun.
- Build check and reference values: `tools/check-build.sh` and `experiment/prompts/prep-gpu.md`.

## Input (1.8/2.0 EM, NN+3N; use it for every run except the build check)

```
2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz
fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16
3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin
3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 e3max=24 no2b_precision=single
```

## Workloads (16O: `A=16 reference=O16 valence_space=O16 method=magnus Operators=R2_p1,R2_n1`)

| Name | Extra parameters |
|---|---|
| HF8 | `basis=HF emax=8` |
| HF8d | HF8 + `compute_obdm=true` |
| NAT12-8 | `basis=NAT use_HF_reference_in_NAT=true emax=12 emax_imsrg=8` |
| NAT14-8 | same with `emax=14` |
| NAT14-8d | NAT14-8 + `compute_obdm=true` |

For every run record: wall time, peak memory, and the split of wall time into setup (read 3N, HF, natural orbitals), IMSRG(2) flow, and density. The code prints a timing profile at the end.

## Part A. State after the maintenance (10 minutes)

1. `scrontab -l | grep -c DISABLED` (report only).
2. State of the two jobs named `prep-q-mech-survive-*` (`sacct`), per section 3 of `experiment/prep/queue/REPORT.md`.
3. Which QOS are available to the user now (is a holiday QOS open?), and the remaining CPU and GPU node-hours of m5410 and m5410_g.
4. Read the NERSC documentation on the `overrun` QOS and record its rules in 5 lines: when it applies, priority, preemption, limits. Do not submit to it.

Done when: four answers are in `REPORT.md`. If jobs cannot be submitted at all, write that, push, and stop.

## Part B. Queue probes (submit at the start and again 2 hours later; they wait while you work)

`sleep 60` jobs, one each: CPU regular 1 node with limits 00:30:00, 04:00:00, 24:00:00, and 48:00:00; CPU shared 16 cores 00:30:00; GPU shared 1 GPU 00:30:00; GPU regular 1 node 00:30:00. Reuse `tools/queue/probe_round.py` if it fits. Cancel your own probes that have not started when the session ends.

Done when: `data/probes.csv` has submit time, start time, and wait for every probe, and `REPORT.md` has one table of waits per shape.

## Part C. CPU node: runs per node-hour at emax = 8 (about 90 minutes)

1. One NAT14-8 and one NAT12-8 run alone with 32 threads: peak memory and the time split. This decides how many fit on a node.
2. HF8 and HF8d packed 16 x 8 threads and 32 x 4 threads.
3. NAT12-8 and NAT14-8 packed as densely as memory allows (stay under 450 GB), and one layout with half as many runs.
4. NAT14-8d in the best layout from step 3.
5. One NAT14-8d run for 48Ca (`A=48 reference=Ca48 valence_space=Ca48`) in the same layout.

Done when: `REPORT.md` has, per workload, the best layout with wall time per run, memory per run, runs per node-hour, and the setup share of the wall time.

## Part D. GPU node with the offload build (about 60 minutes)

1. Digits: HF8d with the offload build against the CPU build. Energies, radii, and OBDM traces must agree to all printed digits. If they do not, report it and stop Part D.
2. HF8, HF8d, and NAT12-8 with 1 GPU + 16 threads per run, 4 runs per node.
3. Several runs per GPU for HF8d: 2 runs per GPU with 8 threads each, and 4 runs per GPU with 4 threads each. Record GPU memory per run. Try CUDA MPS only if it takes under 15 minutes to set up.
4. How many NAT14-8 runs fit in the 256 GB of a GPU node.

Done when: `REPORT.md` has results per node-hour for a GPU node against a CPU node for HF8, HF8d, and the NAT workloads, and one line per workload: use GPU nodes, or not.

## Part E. IMSRG(3)-N7 smoke test (one CPU node, 30 minutes of job time)

Earlier IMSRG(3) runs here crashed, but they ran the full IMSRG(3). The production recipe is IMSRG(3)-N7. Add to the 16O input:

```
IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=<own empty directory per run>
```

Three runs side by side on one node, limit 00:30:00:

1. `basis=HF emax=4 emax_3body_imsrg=2 e3max_imsrg=6`, 16 threads.
2. `basis=HF emax=6 emax_3body_imsrg=4 e3max_imsrg=6`, 48 threads.
3. `basis=NAT use_HF_reference_in_NAT=true emax=12 emax_imsrg=8 emax_3body_imsrg=4 e3max_imsrg=6`, 64 threads.

Done when: for each run `REPORT.md` says crash or no crash, flow steps completed, seconds per flow step, and peak memory. A run cut by the time limit after at least one flow step counts as no crash.

## Part F. Rehearsal of the study's driver (start it early; it runs by itself for 20 to 75 minutes)

As soon as the CPU binary has passed the build check, start once, in the background:

```
bash tools/nat/rehearse.sh > /pscratch/sd/h/heinzm/nat-prep/e8/rehearse.log 2>&1 &
```

It tests the driver of the 10-day study in its own work directory (`/pscratch/sd/h/heinzm/nat-rehearsal-*`): a headless `claude -p` call inside a cron-QOS job, a packed bundle of two build-check runs, and two short agent cycles. Its jobs are named `nat-...` and its work directory is outside yours; these are the only exceptions to rules 4 and 7. Do not change the script or its files.

Done when: the table from its `REHEARSAL.md` is in `REPORT.md`, and for every FAIL the cause as far as the logs show it (`ping.err`, `state/cycles/R0/*/stderr.txt`, `slurm.out`, `bundle.log` in that work directory).

## Deliver (in `experiment/prep/e8/`, committed and pushed)

- `REPORT.md`: first the best layout per workload and the CPU-or-GPU verdict, then Part E, then the rehearsal table (Part F), then the queue table, then what was not measured.
- `summary.json`: per workload the recommended node type, runs per node, threads per run, time limit to request, and memory per run.
- `data/*.csv`: one row per run and per probe, with job ids.
- `DECISIONS.md`, `STATUS.md`.

When everything is pushed, print at most 10 lines: verdicts first, then what is missing.
