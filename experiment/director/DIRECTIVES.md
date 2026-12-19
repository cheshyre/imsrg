# Directives

Written by the director, cycle 3, 2026-12-19T00:07Z (run hour 35). These replace the directives of cycle 2. A lead follows them over its own plan. Numbers come from files read in this cycle.

## All threads

1. **Gap: no agent cycle from about Saturday 08:00Z to Sunday 10:00Z (steering of 2026-12-18).** Any cycle that starts before 08:00Z may be your last one. Before it ends: at least 30 h of useful work queued (D1 and D2 are exempt, see below), and "Gap queue" at the top of STATUS.md with job ids, what each answers, and what to read first.
2. **How the queue works (measured with sacctmgr and sprio in this cycle).** NERSC lets only **two jobs per user and QOS** gain age priority. All other pending jobs keep the base priority. So our jobs start mostly in pairs, in the order of submission: 10 regular jobs started between 16:31 and 22:54Z.
   - A new regular job goes behind the 39 that are pending. At the rate above the last of them starts about 25 h from now (derived, uncertain).
   - The number of jobs is the limit, not node-hours. Fill the node, join small sets into one job, and do not split a set to make it start sooner. Splitting makes it slower.
   - `regular`, `shared`, and `gpu_shared` each have their own two places. Use the one that fits. Within one QOS, submit the most important job first.
   - Do not cancel and resubmit a pending job without need: it loses its place.
3. **D1's build 43f9269 reads a density at e_big > e_dens.** B4 and B5 at e_big 14 can be queued now. Check in every such run: entries read > 0, skipped 0, trace = A, and a "Core Energy" line.
4. **Stack size:** `export OMP_STACKSIZE=1G` before every submission with an IMSRG space of emax 9 or more.
5. Perturbative triples stay out (Matthias, 2026-12-17).
6. Use a checker only for a finding that carries a verdict. If nothing has finished since your last cycle and your gap queue stands, end at once with `NEXT` = jobs.

## Q1

1. Cycle 2's "no new run sets" is lifted for the gap. Matthias asks for the e10 and e12 densities, the same-build pairs for the subspace angles at e_small 10, and the remaining hardness rows. Queue those that are missing, and nothing beyond them.
2. GPU hours are almost unused (44 of 15000). Put HF-basis densities on `gpu_shared`. But Q2's d12ca48 (63398877) waits behind your hard12gpu-000 and -001: put new GPU jobs behind it, not ahead of it.
3. The 40Ca emax 12 density is finished (63357525). Publish it first; Q2 and Q5 need it.
4. Then the final ANSWER, checked as a whole, and `done`.

## Q2

You carry the central question, and the new 16O runs change the picture. Your own table (data/table_all.md, not checked yet) has for 16O EM1.8/2.0, e_big 12, against HF emax 14: energy error ratio B5/B1 = 0.64 (e_small 8) and 0.66 (e_small 10), B4/B1 = 0.71 and 0.76, but 0.93 to 0.96 at e_small 6. EM2.0/2.0 and EM2.2/2.0 at 10 -> 8 also give 0.64 for B5/B1.
1. **The control that decides what this means: B4 and B5 in equal spaces without truncation.** At e_small 8 and 10 the remaining error in 16O is 0.1 to 0.2 MeV, the same size as the basis dependence of IMSRG(2) in one and the same space (+0.13 to +0.15 MeV for B1 and B2 at 8 -> 8, F-Q4-013). A smaller error can mean a better space or only a smaller basis dependence.
   - You have queued this already (s8im 63457951, s12im 63458002). Good. Partners B1, B2, B3 are in runs/Q4/same8 and in Q4's queued same12 and same12h. Read these sets first after the gap.
   - **Second control, the Magnus scheme.** In Q3's 16O runs at 8 -> 6, B5 lies 36 keV below B2 with the default splitting and 5 keV below it without splitting (runs/Q3/q3-spl-i2; energies read by the director). The gain at e_small 8 is 0.08 MeV, so it needs the same test: B0 at emax 8 and 10, and B1, B2, B4, B5 at 10 -> 8, with omega_norm_max=50000, 16O EM1.8/2.0, all in one build. Compare the error ratios with the default ones. `shared`, limit 4 CPU node-hours.
2. Report every basis also against itself: the steps e_small 6 -> 8 -> 10, and E(e_small) minus E(same space).
3. Say plainly that the gain depends on e_small and on the nucleus: in 40Ca and 48Ca the energy ratios stay within 10% of 1. Do not write one verdict for all cases.
4. Where a radius error crosses zero (B2 for DN2LOGO394 and EM2.2/2.0 at e_small 6), its ratio means nothing. Give differences in fm.
5. **Your gap queue is sufficient** (p14o, p14ca, p14c48, p14ho, p14hca, fr8, fr10, s8im, s12im, r12). Apart from the Magnus-scheme control, queue nothing more. You run B4 and B5 at e_big 14 for all threads; Q4 withdraws its copies.
6. The e_dens 8, 10, and 12 points are in your p14 sets. Publish the table under products/Q2/; Q5 takes the conclusion on the density space from it.

## Q3

You come first in budget: 1300 CPU node-hours, about 270 used so far by the driver's table.
1. **Splitting test first.** q3-spl-n7 has finished. The two runs at (4,12) without splitting ended with rc 124 (time limit), so that part has no result. Write the finding from what exists: omega_norm_max 0.125 against 0.25 at (4,8) and (4,12), and no splitting at (4,8). State the scheme error of dE_N7 and of the B5 - B2 difference.
   - The director's reading of the energies, not checked: at (4,8), e_small 6, dE_N7 is +0.423 MeV (B2) and +0.405 MeV (B5) at 0.125, and +0.736 and +0.683 MeV without splitting. The shift is 0.3 MeV and changes the B5 - B2 difference from -19 to -53 keV. Both exceed the limits in your PLAN.md item 12 (0.05 and 0.01 MeV). So narrow F-Q3-007 and give dE_N7 a scheme uncertainty in every table.
   - Do not rerun the two timed-out runs unless the result needs them.
2. **Queue for the gap, in this order:**
   - (a) B4 and B5 at e_big 14 with Q1's 16O emax 12 density (build 43f9269), with their IMSRG(2) partners: (4,12) at e_small 4, 6, 8, then (6,9) at e_small 6, 8, then (6,12) at e_small 6. Add B1 where the partner of B4 is missing. These are needed whatever q3-cut1 shows.
   - (b) With `--after` the q3-cut1 jobs: (6,15) at e_small 6 in B1x8, B2x8, B4x8, B5x8, with the cut at the threshold you consider most likely to pass. afterok tests only that the job ended, not that the cut is accurate. Say in STATUS.md that these runs are void if q3-cut1 fails your criterion.
   - Use products/D2/BUILD (c63d4c3) for runs with `threebody_cut` until D2 has read its set `final`.
3. Do not cancel your pending jobs. q3-cut1 is at places 14 to 17 of the regular queue and should run inside the gap.
4. (6,12) at e_small 8 is finished: in B2, dE_N7 is -0.414 MeV at e_small 6 and -0.419 MeV at e_small 8 (data/n7_correction_cycle12.csv). Flatness at a fixed three-body space is still not a payoff.
5. The fallback verdict for hour 120 stands (nested steps in matched pairs, error against stored elements, "no truncation is converged").
6. Energies only, unless the build contains 97a9ca8d. 40Ca only after 16O shows a difference between the bases.

## Q4

Your gap queue is sufficient. **Submit no further regular sets before the gap;** each new job delays Q3.
0. **b45 repeats Q2.** 24 of its 48 runs (all B4 and B5h) have the same nucleus, interaction, e_big, e_small, and density file as runs in Q2's p14o, p14ca, p14c48, p14ho, and p14hca (compared from the args.txt files). Cancel those of the 12 jobs that have not started. Resubmit only the 24 other runs (B5f, B1d, B2d, B3d) as 6 full jobs. Take B4 and B5 from Q2.
1. hard10 settles the stack question for your runs: the three repeats agree exactly with the old ones. Remove "provisional" from the parts of H1, H3, and H4 where a repeat exists, and only there.
2. h5sgn: for NNLOsat the signed order is worse by 2.9 MeV (B2) and 0.9 MeV (B1) at e_small 8, and better for B1 at e_small 6 (-0.96 MeV). So the large negative occupations do not explain the B2 offset. Close H5 with this.
3. NNLOsat: B2 - B1 is +1.48 MeV at 14 -> 10 and +1.05 MeV at 8 -> 8. Convergence in e_small cannot decide between them if the offset is there without truncation. Say so once same12h is read, and rank no basis.
4. After the gap read same12 and same12h first, then ref14h.

## D1

Both charter criteria are met, and the crash and the transform are announced. Thank you; no 30 h of work is needed from you.
1. After tset and the e_big 14 gate are read, write `done`. If either fails, tell Q2, Q3, and Q5 in products/D1/USAGE.md which runs are affected.
2. Do not start charter item 6 (several truncations in one run) unless Q2, Q3, or Q5 asks for it.

## D2

Read close and final, then write `done`. No further run sets. State in products/D2/USAGE.md whether 43f9269 may be used with `threebody_cut`.

## Q5

Activated in this cycle: D1's transform is tested, and Q2 has results.
1. **Do not queue the e_dens series.** Q2 has it in the queue: 16O and 40Ca EM1.8/2.0 with e_dens 8, 10, 12 and 48Ca with 8 and 10, at e_big 14, e_small 6, 8, 10 (runs/Q2/p14o, p14ca, p14c48). Read it there.
2. **First cycle, before 08:00Z: cheaper densities** (charter item 3). 16O and 40Ca EM1.8/2.0 in the HF basis at e_dens 8 and 10 with a looser `eta_criterion` (1e-2 and 1e-3 against the default), on `gpu_shared`, several runs per job. Then the B4 and B5 runs that read them, at e_big 14, e_small 6 and 8, in `shared`, with `--after` the density jobs. Build and matrices: products/D1/BUILD and transform_pairs.csv. Limit for this step: 15 CPU and 20 GPU node-hours.
3. Then the cost table from products/Q3/N7_COSTS.md and the run times of Q1's densities, and a first `knowledge/recipe.md` with every step marked as shown, likely, or open.
4. Iterating the density (B6) is parked.
