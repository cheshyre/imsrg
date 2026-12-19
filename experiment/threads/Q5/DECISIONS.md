# Decisions of thread Q5

## Cycle 1, 2026-12-19

1. **Nothing is submitted while the jobs of Q3, Q2, and Q4 are missing from the queue.** The director's directive (cycle 3, item 0) gives the few free places to Q3 (4), Q2 (1), Q4 (6), then Q5 (2). The scripts are prepared so that a later cycle submits both jobs with two commands.
2. **Two jobs in total** (one GPU job for all densities, one CPU job for all B4/B5 runs that read them, linked with `--after`), because the number of pending jobs is the limit, not node-hours.
3. **`omega_norm_max=1.0` is added to the density runs** besides the two values of `eta_criterion`. Reason: in the existing flows the number of Magnus operators is already final at ||eta|| < 1e-2 (6 in 16O, 11 in 40Ca), so a looser criterion only saves flow steps, and nearly all the time goes into transforming 190 (e8) or 322 (e10) operators through every Magnus operator. Fewer operators is the setting that can make the density much cheaper. It stays inside the 15 CPU and 20 GPU node-hours of the directive. It is a side lever: only B5 at e_small 8 reads these densities.
4. **Densities with the `gpu` build (gpu2), B4/B5 with 43f9269**, the same two builds as the partners (Q1's GPU densities; Q2's p14o and p14ca), so that the variants are the only difference.
5. **A density from a B2 basis truncated harder (charter item 3, second half) goes to the next set**, because it needs `write_omega=true` in a new writer run and would break the 15 node-hour limit now.
6. Iterating the density (B6) is parked (directive, Q5 item 4).
7. At 01:12Z there were 88 pending jobs, so two places were free. They stay free for Q3 and Q2, whose jobs were not in the list. NEXT is 03:00Z, after the Q3 cycle of 02:00Z and before the gap; an immediate cycle would find the same state.
8. The recipe is in `experiment/threads/Q5/knowledge/recipe.md`, because RULES item 2 allows writing only in the thread's own directories.
9. The eta runs are kept although the estimate says they save at most 7%: the directive asks for them, and the estimate says nothing about the quality of the density.
10. F-Q5-001 gets no checker now: it is an estimate marked likely, and the prepared runs test it directly.
