Cycle 9, 2026-12-21T00:07Z, started.
On track, waiting for jobs: the recipe stays frozen MP2 orbitals (B3) with extra cost put into e_small; where an IMSRG(2) density is wanted, its cheapest form is the truncated MP2 basis at e_dens 10 with omega_norm_max 1.0 (likely for EM1.8/2.0; the combination and NNLOsat are running).

Cycle 8, 2026-12-20, closed. Done criteria met: 0 of 2 (recipe.md exists, steps 3b for NNLOsat and 4 open).
- Done: F-Q5-006 filled for 40Ca and confirmed by a checker: the truncated-basis density gains 32 keV at e_small 8 (2% of the step to 10) and 0.2 keV at e_small 10. comp complete, 42 of 42 runs (F-Q5-007, claim unchanged). cheapb 8 of 36 runs read (data/cheapb.md).
- Running: trunch 63537312 (2 densities, then 12 readers), cheapb 63517735, onerun 63546949, truncns 63537373 (one run left, only its radius missing).
- Next: trunch (NNLOsat), then cheapb and onerun, see PLAN.md, "Next cycles". No further sets planned, so the queue holds less than 48 h (decision 59).
- Needs: nothing from other threads. Node-hours booked at the start of the cycle: cpu 60.4 of 250, gpu 2.7 of 1500; nothing submitted since.
