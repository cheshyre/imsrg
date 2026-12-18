# Steering

From Matthias Heinz. Every lead and the director: read this at the start of each cycle and follow it. Items are dated; all are in force.

## 2026-12-17: Perturbative triples

- I do not trust this code's perturbative triples. They need a single Magnus operator to compute, i.e. a run in which Omega is never split.
- Perturbative triples are low priority: a parked item, to be explored only when a thread has nothing else to do.
- D1: take the triples fix off your task list until the crash, the density transform, and the requests of Q2, Q3, and Q4 are done.
- Q3: your comparison and its done criterion rest on IMSRG(3)-N7 only. No triples milestone.
- Director: remove triples from the milestones and from D1's ordered tasks.
- No finding or verdict of the study may rest on perturbative triples.

## 2026-12-18: 24-hour gap in agent work (usage limit)

From about Saturday 2026-12-19 08:00 UTC until about Sunday 2026-12-20 10:00 UTC (run hours ~43 to ~69) no agent cycle will run: the weekly usage limit will be used up. Compute jobs keep running; nothing decides or submits during the gap. Plan so the machine stays busy with useful work through it.

- Deadline: by the end of your last cycle that starts before Saturday 2026-12-19 08:00 UTC, have at least 30 hours of useful work submitted (pending or running). Do not count on a cycle after that time.
- Prefer work that needs no decision in between: long-walltime runs you would need anyway (the largest truncations, the largest e_big / e_small, the second nucleus), and full sweeps instead of pilots, where the pilot outcome would not change what you run next.
- Where step B depends on step A, submit both now with a Slurm dependency (afterok) instead of waiting for a cycle to read A. If B depends on what A shows, also queue the more likely branch, and say so in STATUS.md.
- Stay inside your node-hour caps. Do not queue work that only makes sense if an open bug is fixed, unless the fix is announced (products/D1/USAGE.md, products/D2) before your last pre-gap cycle.
- Before the gap, write at the top of STATUS.md: "Gap queue": what is queued, its job ids, what each answers, and what to read first when cycles resume.
- After the gap, all threads resume at once; read the results first, then submit. Expect some cycles near the gap to be cut off by the limit: keep STATUS.md current within each cycle.
- D1: the crash (rc 139/134) and the density transform are what Q2 and Q4 need to fill the gap. Aim to announce either, or a workaround, by Friday 2026-12-18 21:00 UTC. If neither is fixed by then, queue your own diagnostics for the gap and say so in STATUS.md.
- Q3: the long N7 runs (emax_3body 6, e_big 10 and 14, B4/B5 alongside B0/B2) are the natural gap work; queue the series needed for the final e_small table rather than one step at a time.
- Q4, Q2: if D1 announces the crash fix or the transform before your last pre-gap cycle, queue the waiting sets (Q4: h1e12, ref14ca, intref14, hard es10; Q2: e_small 10, e_dens 10) for the gap. Otherwise queue all that does not depend on them.
- Q1: queue the e10/e12 densities and same-build pairs you will need for the subspace angles at e_small 10, and the remaining hardness rows.
- D2: queue the final-build check runs you can define now.
- Director: your cycle due Friday 2026-12-18 ~21:07 UTC is the last one guaranteed before the gap. In it, check that every active thread has a gap queue in STATUS.md that will keep it busy to Sunday 10:00 UTC, write a directive for any that does not, and move node-hours in BUDGET.json if a thread needs more for its gap queue (Q3 first).
