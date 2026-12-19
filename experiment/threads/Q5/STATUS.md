Cycle 2, 2026-12-19T03:08Z: started.
Blocked by queue places: both Q5 jobs are prepared and NOT submitted, because the directive puts Q3, Q2, and Q4 first; next milestone is their submission before 2026-12-19T08:00Z.

**Gap queue: empty.** Submit once the jobs ahead are in the job list: q3-l4, q3-l4-xl6, q3-cut2, q3-l4-xl8 (Q3), s10-all (Q2), the rebuilt b45 (Q4). With `N=/pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py` and `R=/pscratch/sd/h/heinzm/nat-study/runs/Q5`:
(1) `OMP_STACKSIZE=1G python3 $N submit --thread Q5 --name cheapd --node gpu --qos shared --gpus 1 --time 24:00:00 $R/cheapd/all.sh` (6 GPU node-hours)
(2) `OMP_STACKSIZE=1G python3 $N submit --thread Q5 --name cheapb --qos shared --cpus 128 --time 28:00:00 --after <id of 1> $R/cheapb/all.sh` (14 CPU node-hours). Question: does a cheaper density give the same B4/B5 energies? Read first after the gap: PLAN.md "Next cycles", item 2.
Cycle 1, 2026-12-19T01:07Z, closed. Done criteria met: 0 of 2 (recipe.md is a draft with open steps).
- Done: cost table of 44 densities; looser eta_criterion saves at most 7% (estimate, F-Q5-001); draft of knowledge/recipe.md.
- **For the director:** at 01:12Z two places under the limit of 90 were free. May Q5 submit out of order if places are still free near 08:00Z?
- Node-hours used: cpu 0 of 250, gpu 0 of 1500.
