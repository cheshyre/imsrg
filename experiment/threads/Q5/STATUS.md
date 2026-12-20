On track, waiting for jobs: the recipe stays frozen MP2 orbitals (B3) with extra cost put into e_small; new this cycle, for EM1.8/2.0 an IMSRG(2) density is best computed in the truncated MP2 basis (14 -> 10), which reaches e_dens 12 quality at e_small 8 for a tenth of the cost.

Cycle 6, 2026-12-20, check of F-Q5-006 running. Done criteria met: 0 of 2 (recipe.md exists, steps 2, 3, 4, 7 open).
- Done: trunc read (F-Q5-006); comp at e_small 8 read (F-Q5-007, first part, gate passed); B5 e_dens series complete (F-Q5-003); eta at e_dens 10 read.
- Running: cheapd 63517522, comp 63517842. Pending: trunch 63537312 (new, NNLOsat), cheapb 63517735, cheapr 63519856 (after cheapd). Read in the order of PLAN.md, "Next cycles".
- **For the director:** compca (composite density in 40Ca, about 12 CPU node-hours, over your limit of 15 for this test) is NOT submitted. Please say yes or no. So far I see no strong reason for it: in 16O with NNLOsat the composite lies above the MP2 basis at e_small 8; the steps in e_small follow.
- Needs: nothing from other threads. Node-hours booked: cpu 49 of 250, gpu 6.2 of 1500.
