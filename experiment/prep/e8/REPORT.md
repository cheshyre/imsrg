# emax = 8 efficiency and queue check (prep session 4, 2026-12-17)

(in progress)

## Part A. State after the maintenance (checked 2026-12-17 09:22 UTC)

1. `scrontab -l | grep -c DISABLED`: **0** (no disabled entries).
2. Survival jobs (sacct, times local PST): `prep-q-mech-survive-cron` 63248084 and `prep-q-mech-survive-shared` 63248085 are both **COMPLETED**. Both were submitted 2026-12-15 06:36 PST with `--begin=2026-12-17T08:00` (read as local time... start shows 2026-12-17T00:00:07 and 00:00:30 PST = 08:00 UTC). So pending jobs **survived the Dec 16 maintenance** and started at their begin time, in the cron and the shared QOS.
3. QOS: the association lists cron, debug, debug_preempt, gpu_*, **holiday_cpu, holiday_gpu**, interactive, jupyter, largemem, overrun, preempt, regular_0/1, resv, shared, shared_interactive, shared_overrun, xfer. The holiday QOS exist (priority 1440, 48 h, half charge) but are **not open**: `sbatch --test-only -q holiday_cpu ...` still answers "Job request does not match any supported policy". Remaining (iris, 09:22 UTC): **m5410 CPU 10,000 - 6,643.3 = 3,356.7 node-hours** (this user charged 592.8); **m5410_g GPU 19,000 - 332.4 = 18,667.6 node-hours**.
4. `overrun` QOS (docs.nersc.gov/jobs/policy, read 2026-12-17; not submitted to):
   - When: only for projects whose allocation is exhausted (zero or negative balance); free of charge (QOS factor 0).
   - Priority: "very low", below every charged QOS; jobs start only on otherwise idle nodes.
   - Preemption: preemptible after 2 hours of run time (`--requeue` lets Slurm requeue them).
   - Limits: max 48 h wall, submit limit 5000; `overrun` for full nodes, `shared_overrun` for up to half a node (sacctmgr: MaxWall 2-00:00:00, MaxSubmitPU 5000).
   - Use for the study: none while m5410 has hours left; it is a free fallback only after the CPU allocation runs out, and only for checkpointed jobs longer than 2 h.
