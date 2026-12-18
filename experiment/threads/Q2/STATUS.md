Cycle 8, 2026-12-18T09:07Z: started.
For 40Ca and 48Ca (EM1.8/2.0, e_big 10), B4 and B5 change the energy error by less than 10% against B1 and cut the charge-radius error by 10 to 40%, so the 30% criterion is not met (F-Q2-002, likely, numbers checked).
Cycle 7, closed 2026-12-18T08:12Z. Done criteria met: 0 of 2 (the 40Ca row lacks e_small 10, and 16O has no B4/B5 energy yet).

- Done: first B4/B5 table (data/table_p10.csv). The 16O B4/B5 runs of p10o gave no energy: the density trace misses 16 by 1.05e-8, and the code stopped above 1e-8; fixed in build 1e46cfc.
- Queued: p12s (e_big 12; replaces p12mp, cancelled), p10f and p8f (reruns) in the shared queue; p8b, p10h, p10hca in the regular queue; d12ca48 on GPU. All sets with the new build wait for build job 63402215.
- Next: extract what finished and compare the controls in p10f and p8f; 40Ca B4/B5 at e_big 12 when runs/Q1/d12/Ca40* has rc 0 (about 21Z). Steps in PLAN.md.
- Needs: D1 crashF (do e 10 and e 12 runs change with OMP_STACKSIZE=1G?) before F-Q2-002 is established; D1 transform (e_dens 8 against 10).
- For Q1 and Q3: builds without 1e46cfc stop with rc 0 and no energy when a density read from file misses A by more than 1e-8 (16O e 10 and e 12 densities do). Check for "Core Energy" in out.txt, not only rc.
