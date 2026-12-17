# emax = 8 efficiency and queue check (prep session 4, 2026-12-17)

Branch `nat-experiment/prep-e8`. Session 09:22-13:22 UTC; measurements 09:22-11:46 UTC. All numbers measured unless marked **derived**.
Input: 1.8/2.0 EM NN+3N (NO2B, e3max 24, single precision), hw 16; 16O unless stated. CPU build `nat-prep/cpu/builds/libsci-zen3`, GPU offload build `nat-prep/gpu/builds/gpu2` (IMSRG_USE_GPU=ON, comm122+comm222); both pass the build check.
Raw data: `data/runs.csv` (one row per run), `data/probes.csv`, `data/ledger.csv`, profiles in `data/profiles/`. Decisions: `DECISIONS.md`.
Budget used: 9.1 CPU + 1.4 GPU node-hours = 10.4 of 60.

## 1. Best layout per workload and CPU-or-GPU verdict

Runs per node-hour = runs per node x 3600 / (slowest run of the layout). GPU node: 4 x (1 GPU + 16 cores + 64 GB); measured in GPU shared slots (one quarter node; a 2-GPU slot is half a node), scaled to a node.

| Workload | Best layout | Node | Wall per run | Memory per run | Runs per node-hour | Setup share of wall | Best on the other node type | Verdict |
|---|---|---|---|---|---|---|---|---|
| HF8 | 32 x 4 threads | CPU | 772 s (13 min) | 8.2 GB | **149** | 41% | GPU: 4 runs per GPU x 4 threads, 132 per GPU node-hour (0.88x) | **CPU.** The GPU is a usable overflow (0.88x, results identical). |
| HF8d | 4 runs per GPU x 4 threads (16 per GPU node) | GPU | 1622 s (27 min) | 8.4 GB host, 0.83 GB GPU | **35.5** (35.8 with MPS) | 19% | CPU 32 x 4: 22.5 (16 x 8: 21.6) | **GPU** (1.58x per node-hour, and the GPU allocation is 5.6x larger). |
| NAT12-8 | 7 x 18 threads (6 x 21: 10.4, same within 2%) | CPU | 2373 s (40 min) | 57.2 GB | **10.6** | 93% | GPU: does not fit 64 GB per GPU (OOM); 2 per node: 3.1 | **CPU.** |
| NAT14-8 | 5 x 25 threads (4 x 32: 5.6, same within 2%) | CPU | 3131 s (52 min) | 76.9 GB | **5.7** | 94% | GPU: 1.8 (2 per node measured), at most ~2.7 with 3 per node (**derived**) | **CPU.** |
| NAT14-8d | 4 x 32 threads | CPU | 3714 s (62 min) | 76.8 GB | **3.9** | 64% (density 32%) | GPU not run: setup alone takes 3830 s on a GPU slot (16 threads), at most 3 runs fit per node: < 2.8 (**derived**) | **CPU.** |
| NAT14-8d, 48Ca | 4 x 32 (one 48Ca run beside 3 16O runs) | CPU | 5614 s (94 min) | 76.8 GB | 2.6 (**derived** for 4 x 48Ca) | 56% (density 41%, 2291 s = 2.0x 16O) | - | CPU |

Findings:
- **Natural-orbital runs are all setup.** At emax 14 -> 8 the IMSRG(2) flow takes 2 min (135 steps, 0.9 s per step); 91-96% of the wall is the 3N read (~5 min), HF at emax 12/14 and the normal ordering `HF_GetNormalOrderedH` (29-33% of the profile), HF_Solve (10%). So the GPU offload, which speeds up only commutators, cannot help them, and more threads per run help little (NAT14-8: 1747 s at 64 threads, 2456 s at 32, 3131 s at 25). Throughput is limited by memory: 77 GB (NAT14) and 57 GB (NAT12) per run, flat from the 3N read on.
- **Packing beyond ~4 NAT14 or ~6 NAT12 runs gains nothing** (5x25 vs 4x32: +2%; 7x18 vs 6x21: +2%): the setup phases share memory bandwidth and the file system. `summary.json` takes the measured best (5x25, 7x18); the smaller counts (4x32, 6x21) are just as good and have a shorter wall and more memory headroom.
- **Densities are where the offload pays.** HF8d: the density step (190 operator transformations) goes through the offloaded commutators, so a 1-GPU run with 16 threads does the density in 480 s against 2186 s for a CPU run with 8 threads. Several runs per GPU raise throughput: 1 / 2 / 4 runs per GPU give 22.2 / 31.9 / 35.5 runs per GPU node-hour.
- **GPU memory is not a constraint**: 0.83 GB per run on the A100 (HF8 offload, per process; 3.4 GB total for 4 runs). Host memory (64 GB per GPU) is.
- **CUDA MPS** (set up in 3 lines, started and served 4 clients) changes nothing: HF8 436 vs 437 s, HF8d 1607 vs 1622 s. Not needed.
- **D1 digits:** HF8d with the offload build (1, 2 and 4 runs per GPU) and with the CPU build agree to all printed digits: EHF -90.2587733, Core Energy -126.886466, R2_p1_IMSRG 50.238078962370, R2_p1_OBDM_trace 50.238078942659, R2_n1_IMSRG 49.466937671723, R2_n1_OBDM_trace 49.466937653165, OBDM traces 7.9999999957 (Z and N). The same holds for HF8 and NAT12-8/NAT14-8 energies between the CPU and GPU runs (`data/runs.csv`).
- **D4:** a NAT14-8 offload run peaks at 77.0 GB host memory (GPU memory negligible), so **3 runs fit in a 256 GB GPU node** (231 GB; tight, 2 is safe). It does not pay: 4009 s per run with 16 threads.
- HF8 alone vs earlier sessions: the CPU REPORT's emax 8 IMSRG(2) (16 x 8, 7 min, 8.3 GB) is reproduced (449 s, 8.2 GB).

All layouts measured:

| Workload | Node | Layout | Runs measured | Wall per run, max (s) | Peak RSS per run (GB) | GPU mem per run (GB) | Setup (s) | IMSRG(2) flow (s) | Density (s) | Setup share | Runs per node | Runs per node-hour | Job |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NAT12-8 | CPU | alone2x32-sock | 1 | 1436 | 57.2 | - | 1298 | 120 | - | 0.90 | - | - | 63352929 |
| NAT14-8 | CPU | alone2x32-sock | 1 | 2456 | 76.9 | - | 2299 | 118 | - | 0.94 | - | - | 63352929 |
| HF8 | CPU | 16x8 | 16 | 449 | 8.2 | - | 180 | 239 | - | 0.40 | 16 | 128.3 | 63352930 |
| HF8 | CPU | 32x4 | 32 | 772 | 8.2 | - | 315 | 408 | - | 0.41 | 32 | 149.3 | 63352930 |
| HF8d | CPU | 16x8 | 16 | 2666 | 8.2 | - | 181 | 240 | 2186 | 0.07 | 16 | 21.6 | 63352931 |
| HF8d | CPU | 32x4 | 32 | 5111 | 8.2 | - | 320 | 415 | 4111 | 0.07 | 32 | 22.5 | 63352932 |
| NAT12-8 | CPU | 3x42 | 3 | 1307 | 57.2 | - | 1132 | 125 | - | 0.89 | 3 | 8.3 | 63353417 |
| NAT12-8 | CPU | 6x21 | 6 | 2073 | 57.2 | - | 1860 | 141 | - | 0.92 | 6 | 10.4 | 63353415 |
| NAT12-8 | CPU | 7x18 | 7 | 2373 | 57.2 | - | 2113 | 145 | - | 0.93 | 7 | 10.6 | 63353779 |
| NAT14-8 | CPU | 2x64 | 2 | 1747 | 76.9 | - | 1584 | 120 | - | 0.91 | 2 | 4.1 | 63353407 |
| NAT14-8 | CPU | 4x32 | 4 | 2554 | 76.9 | - | 2373 | 119 | - | 0.94 | 4 | 5.6 | 63353405 |
| NAT14-8 | CPU | 5x25 | 5 | 3131 | 76.9 | - | 2896 | 132 | - | 0.94 | 5 | 5.7 | 63353778 |
| NAT14-8d | CPU | 4x32 | 3 | 3714 | 76.8 | - | 2367 | 119 | 1170 | 0.64 | 4 | 3.9 | 63353418 |
| HF8 | GPU offload | 1gpu16 | 1 | 176 | 8.4 | - | 113 | 58 | - | 0.64 | 4 | 81.9 | 63352945 |
| HF8d | GPU offload | 1gpu16 | 1 | 649 | 8.4 | - | 108 | 57 | 480 | 0.17 | 4 | 22.2 | 63352945 |
| HF8d | GPU offload | 2perGPUx8 | 2 | 903 | 8.4 | - | 178 | 72 | 646 | 0.20 | 8 | 31.9 | 63352947 |
| HF8d | GPU offload | 4perGPUx4 | 4 | 1622 | 8.4 | - | 305 | 120 | 1176 | 0.19 | 16 | 35.5 | 63352947 |
| NAT12-8 | GPU offload | 1gpu16-in-2gpu-slot | 1 | 2337 | 57.3 | - | 2180 | 134 | - | 0.93 | 2 | 3.1 | 63353072 |
| NAT14-8 | GPU offload | 1gpu16-in-2gpu-slot | 1 | 4009 | 77.0 | - | 3830 | 132 | - | 0.96 | 2 | 1.8 | 63352948 |
| HF8 | GPU offload | 1gpu16 | 1 | 179 | 8.4 | 0.83 | 115 | 58 | - | 0.64 | 4 | 80.4 | 63353866 |
| HF8 | GPU offload | 2perGPUx8 | 2 | 254 | 8.4 | 0.83 | 174 | 72 | - | 0.69 | 8 | 113.6 | 63353866 |
| HF8 | GPU offload | 4perGPUx4 | 4 | 437 | 8.4 | 0.83 | 304 | 119 | - | 0.70 | 16 | 131.7 | 63353866 |
| HF8 | GPU offload | 4perGPUx4-MPS | 4 | 436 | 8.4 | 0.83 | 304 | 119 | - | 0.70 | 16 | 132.3 | 63354096 |
| HF8d | GPU offload | 4perGPUx4-MPS | 4 | 1607 | 8.4 | 0.83 | 307 | 120 | 1162 | 0.19 | 16 | 35.8 | 63354096 |

"alone2x32-sock": NAT14-8 and NAT12-8 on one node, one per socket, 32 threads each (C1).

## 2. Part E: IMSRG(3)-N7 smoke test (job 63352933, one CPU node, limit 00:30:00)

`IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true`, own scratch per run, OMP_STACKSIZE=1G, three runs side by side.

| Run | Threads | Crash? | Flow steps | Seconds per flow step | Peak memory | Result |
|---|---|---|---|---|---|---|
| HF emax 4, emax_3body_imsrg 2, e3max_imsrg 6 | 16 | **no crash**, finished (exit 0) | 111 (s = 53.5) | 1.31 | 0.19 GB | EHF -89.6051528, Core Energy -118.899391 |
| HF emax 6, emax_3body_imsrg 4, e3max_imsrg 6 | 48 | **no crash**, finished (exit 0) in 1552 s | 109 (s = 52.4) | 12.5 | 1.6 GB | EHF -90.0183214, Core Energy -124.752850 |
| NAT 12 -> 8, emax_3body_imsrg 4, e3max_imsrg 6 | 64 | **no crash**, cut by the time limit after 32 steps (s = 14.0) | 32 | 28.2 (setup 882 s) | not per run: the job's batch step peaked at 67.9 GB in total, so <= 66 GB; the setup of NAT12-8 alone needs 57 GB | E(s=14) -125.971817 |

So the earlier crash (segfault in `comm233_pp_hhss`, 434 GB) does not occur with the N7 recipe: `imsrg3_n7=true` runs at 16-64 threads with the realistic input, in small memory. A full NAT12 -> 8 IMSRG(3)-N7 flow would need roughly 110 steps x 28 s = ~55 min at 64 threads (**derived**; step cost grows along the flow, so request 2 h).

## 3. Part F: rehearsal of the study's driver

`bash tools/nat/rehearse.sh`, started 09:23, finished 09:44 UTC. Work directory `/pscratch/sd/h/heinzm/nat-rehearsal-12170923`.

| Check | Result |
|---|---|
| init | PASS |
| ping-submit | PASS (job 63352915) |
| ping | PASS (claude -p answered inside a cron job) |
| bundle-submit | PASS (submitted 2 runs in 1 jobs: 63352916) |
| run-chk_a | PASS (	Maximum resident set size (kbytes): 88308) |
| run-chk_b | PASS (	Maximum resident set size (kbytes): 89428) |
| cycle1 | PASS (cost 0.43, turns 7) |
| cycle1-args | PASS |
| worker | PASS (RESULT.md written) |
| commit | PASS |
| answer | PASS (Core Energy -142.649636 MeV in both runs.; second cycle woken by the finished job: yes) |
| status | PASS |
| wake-job | PASS (job 63353182, cancelled now) |

No FAIL, so there are no causes to report.

## 4. Queue waits (probes, sleep 60; minutes from submit to start)

r1 submitted 09:22 UTC (the morning after the Dec 16 maintenance), r2 submitted 11:22 UTC.

| Shape | r1 wait (min) | r2 wait (min) |
|---|---|---|
| cpu-reg-0030 | 6.0 | 0.8 |
| cpu-reg-0400 | 6.0 | 0.7 |
| cpu-reg-2400 | 9.4 | 1.0 |
| cpu-reg-4800 | 9.4 | 1.7 |
| cpu-shared16-0030 | 3.8 | 0.4 |
| gpu-shared1-0030 | 3.0 | 0.3 |
| gpu-reg-0030 | 8.6 | 0.3 |

All 14 probes started; none had to be cancelled. Waits were 0.3-9.4 min in normal operation the day after the maintenance, including 24 h and 48 h full CPU nodes and a GPU regular node. The measurement jobs themselves waited 3.8-26 min (CPU regular, 30 min-2.5 h limits, submitted 09:25-10:22) and 0.3-13 min (GPU shared) (`data/jobs.csv`).

## Part A. State after the maintenance (checked 2026-12-17 09:22 UTC)

1. `scrontab -l | grep -c DISABLED`: **0** (no disabled entries).
2. Survival jobs (sacct, times local PST): `prep-q-mech-survive-cron` 63248084 and `prep-q-mech-survive-shared` 63248085 are both **COMPLETED**. Both were submitted 2026-12-15 06:36 PST with `--begin=2026-12-17T08:00` (started 2026-12-17T00:00:07 and 00:00:30 PST = 08:00 UTC). So pending jobs **survived the Dec 16 maintenance** and started at their begin time, in the cron and the shared QOS.
3. QOS: the association lists cron, debug, debug_preempt, gpu_*, **holiday_cpu, holiday_gpu**, interactive, jupyter, largemem, overrun, preempt, regular_0/1, resv, shared, shared_interactive, shared_overrun, xfer. The holiday QOS exist (priority 1440, 48 h, half charge) but are **not open**: `sbatch --test-only -q holiday_cpu ...` still answers "Job request does not match any supported policy". Remaining (iris, 09:22 UTC): **m5410 CPU 10,000 - 6,643.3 = 3,356.7 node-hours** (this user charged 592.8); **m5410_g GPU 19,000 - 332.4 = 18,667.6 node-hours**.
4. `overrun` QOS (docs.nersc.gov/jobs/policy, read 2026-12-17; not submitted to):
   - When: only for projects whose allocation is exhausted (zero or negative balance); free of charge (QOS factor 0).
   - Priority: "very low", below every charged QOS; jobs start only on otherwise idle nodes.
   - Preemption: preemptible after 2 hours of run time (`--requeue` lets Slurm requeue them).
   - Limits: max 48 h wall, submit limit 5000; `overrun` for full nodes, `shared_overrun` for up to half a node (sacctmgr: MaxWall 2-00:00:00, MaxSubmitPU 5000).
   - Use for the study: none while m5410 has hours left; it is a free fallback only after the CPU allocation runs out, and only for checkpointed jobs longer than 2 h.


## 6. Not measured

- NAT14-8d on a GPU node (verdict derived from the setup time of NAT14-8 on a GPU slot).
- NAT12-8 at 4 runs per full GPU node (256 GB): only 1-GPU slots (64 GB, OOM) and 2-GPU slots were used; full GPU nodes were avoided because of their usual waits.
- NAT14-8d in layouts other than 4 x 32 (chosen before C3 finished; C3 then showed 4x32 and 5x25 equal).
- Per-run peak memory of the Part E NAT run (only the job total).
- GPU memory per run for NAT runs and for d-a/d-c (the sampler was fixed at 10:30; the HF8 rerun d-e gives the per-run GPU memory).
- Only one 48Ca run; its density cost relative to 16O is from that one run.
