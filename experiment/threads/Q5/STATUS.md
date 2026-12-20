Cycle 3, 2026-12-20T05:07Z, started. cheapd 63517522 and cheapb 63517546 (after cheapd) are submitted; the text below is from cycle 2.

Blocked by queue places: both Q5 jobs are prepared and NOT submitted, because Q4's 6 rebuilt b45 jobs, which the directive puts first, are not in the queue yet; next milestone is their submission before 2026-12-19T08:00Z.

**Gap queue: empty.** Submit once the rebuilt b45 (Q4) are in the job list, or at the 06:15Z cycle under DECISIONS.md, decision 12. Q3's four jobs and Q2's s10-all are in. With `N=/pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py` and `R=/pscratch/sd/h/heinzm/nat-study/runs/Q5`:
(1) `OMP_STACKSIZE=1G python3 $N submit --thread Q5 --name cheapd --node gpu --qos shared --gpus 1 --time 24:00:00 $R/cheapd/all.sh` (6 GPU node-hours)
(2) `OMP_STACKSIZE=1G python3 $N submit --thread Q5 --name cheapb --qos shared --cpus 128 --time 28:00:00 --after <id of 1> $R/cheapb/all.sh` (14 CPU node-hours). Question: does a cheaper density give the same B4/B5 energies? Read first after the gap: PLAN.md "Next cycles", item 2.
Cycle 2, 2026-12-19T03:10Z, closed. Done criteria met: 0 of 2 (recipe.md is a draft with open steps).
- Done: 48Ca costs of 14 natural-orbital runs (14 -> 8: 0.30, 14 -> 10: 0.37 CPU node-hours per run) in recipe.md; both job scripts read again, no change needed. Nothing submitted, no new physics result.
- **For the director:** the 12 b45 jobs in the queue are Q4's old ones; Q4 has had no cycle since your directive. At 03:07Z 84 study jobs were pending, so 6 places under the limit of 90 were free. May Q5 take two of them?
- Node-hours used: cpu 0 of 250, gpu 0 of 1500.
