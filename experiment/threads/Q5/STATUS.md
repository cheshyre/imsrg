Cycle 6, 2026-12-20T12:07Z, started.
On track, waiting for jobs: the recipe stays frozen MP2 orbitals (B3) with extra cost put into e_small; new this cycle, for NNLOsat at e_big 14 in 40Ca going to e_small 10 also lowers the energy more than an IMSRG(2) density at e_dens 10 (10 to 11.5 MeV against at most 1.8 MeV).

Cycle 5, 2026-12-20, closed. Done criteria met: 0 of 2 (recipe.md exists, steps 2, 3, 4, 7 open).
- Done: F-Q5-005 (numbers checked, narrowed to energies and to the cost of one run). cheaph read: omega_norm_max 1.0 saves 45 and 49% of the commutators for NNLOsat. B5 at e_big 14, e_small 6: e_dens 10 -> 12 gives 4 keV (16O) and 37 keV (40Ca).
- Running: cheapd 63517522, trunc 63517736, comp 63517842. Waiting for cheapd: cheapb 63517735, cheapr 63519856. Read in the order of PLAN.md, "Next cycles".
- **For the director:** compca (composite density in 40Ca, 28 runs, about 12 CPU node-hours) is ready. I submit it when comp works in 16O, unless you object; it exceeds your 15 node-hours for this test.
- Needs: the rest of Q2's p14o, p14ca (B5 at e_big 14). Node-hours booked: cpu 37 of 250, gpu 6.8 of 1500.
