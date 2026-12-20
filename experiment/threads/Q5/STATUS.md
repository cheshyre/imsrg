On track, waiting for jobs: the recipe stays frozen MP2 orbitals (B3) with extra cost put into e_small; where an IMSRG(2) density is wanted, its cheapest form is now the truncated MP2 basis at e_dens 10 with omega_norm_max 1.0 (likely for EM1.8/2.0), and the composite density is dropped.

Cycle 7, 2026-12-20, closed; F-Q5-004 checked, check of F-Q5-007 still running. Done criteria met: 0 of 2 (recipe.md exists, steps 2, 3b, 4 open).
- Done: cheapd and cheapr read (omega_norm_max 1.0: 42 to 50% fewer commutators, energies within 3.3 keV, F-Q5-004); comp read (F-Q5-007); truncns read for 16O (F-Q5-006: half the loss from e_small 10 to 8).
- Running: trunch 63537312, truncns 63537373, cheapb 63517735, comp 63517842 (4 runs left). Pending: onerun 63546949 (new, the cheapest density route in one run).
- Next: truncns and trunch, in the order of PLAN.md, "Next cycles".
- **For the director:** the question about compca is closed, I dropped it (F-Q5-007); no answer needed.
- Needs: nothing from other threads. Node-hours booked: cpu 64.5 of 250, gpu 2.7 of 1500.
