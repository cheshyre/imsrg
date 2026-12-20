Likely, for EM1.8/2.0: one pass with frozen natural orbitals from the MP2 density (B3) at e_big 14, and extra cost goes into e_small, at 0.24 / 0.29 / 0.30 CPU node-hours per run for 14 -> 8 and 0.30 / 0.36 / 0.37 for 14 -> 10 (16O / 40Ca / 48Ca, measured with B2); for NNLOsat in 40Ca the larger e_small also lowers the energy more than an IMSRG(2) density at e_dens 10 (likely); where an IMSRG(2) density is wanted, its cheapest form is e_dens 10 in the truncated MP2 basis with omega_norm_max 1.0 (likely for EM1.8/2.0, the combination and NNLOsat are running).

Recipe with costs and the list for the new code: knowledge/recipe.md.

## Supporting findings

- F-Q5-006 (likely; first part checked, the control without splitting of Omega not): EM1.8/2.0, e_big 14: hybrid orbitals from the density in the truncated B2 basis (14 -> 10) halve the loss from e_small 10 to 8 in 16O (28 against 59 keV), like a density at e_dens 12 at about 10 times the cost. In 40Ca the gain at e_small 8 is 32 keV, against a step in e_small of 1.3 MeV.
- F-Q5-007 (likely; numbers checked, claim narrowed after the check): 16O, e_big 14: the composite density removes most of the dependence on e_dens, but shows no advantage over the MP2 density for NNLOsat at e_small 8 and 10 (42 to 542 keV higher; the basis offset is not measured) and gains at most 56 keV for EM1.8/2.0. Not recommended, a decision on cost; 40Ca is not tested.
- F-Q5-005 (likely; numbers checked, claim narrowed after the check): energies, NNLOsat, e_big 14, e_small 8: going to e_small 10 lowers the energy by 0.28 to 0.42 MeV (16O) and 10.0 to 11.5 MeV (40Ca); the IMSRG(2) density at e_dens 10 instead of the MP2 density at 14 raises it by 0.44 to 0.48 MeV in 16O and changes it by -1.8 to +0.2 MeV in 40Ca.
- F-Q5-003 (likely; numbers checked, claim narrowed after the check): EM1.8/2.0, plain B4: e_dens 10 -> 12 lowers the energy by 103 and 106 keV in 40Ca and by 4 and 21 keV in 16O (e_small 6, 8). The MP2 basis loses the same in 40Ca, so the cut of the space matters, not the density method. B5 at e_big 14 loses 4, 24, 27 keV in 16O and 37, 42, 184 keV in 40Ca at e_small 6, 8, 10 (not checked).
- F-Q5-004 (likely, numbers checked, wording corrected): omega_norm_max 1.0 saves 42 to 50% of the commutators of a density run in 16O and 40Ca (e_dens 8 and 10) and changes the energies in the truncated space by at most 3.3 keV (e_big 8). eta_criterion 1e-2 saves at most 7% and shifts NNLOsat energies in 40Ca by up to 146 keV.
- F-Q5-002 (likely; numbers checked, claim narrowed after the check): in 40Ca and 48Ca at e_big 14, e_small 8 -> 10 lowers the energy by 1266 and 2255 keV, the IMSRG(2) density (e_dens 10, B5 for B2) by 57 and 8 keV. In 16O no order follows from the data.
- Q4's answer (likely): B3 for all interactions with MP2 densities; it agrees with B2 without truncation and lies below it for hard interactions at e_small 6 and 8.
- D-001 (director, likely): for EM1.8/2.0 the IMSRG(2) density gives no better truncation; for NNLOsat in 16O it halves the truncation error, and frozen MP2 orbitals come within 2 to 10% of B5.
- B3 against B2 at e_big 14, EM1.8/2.0 (measured energies, differences derived, not checked): -7, +3, +15 keV at e_small 6 and -28, -23, -10 keV at e_small 8 in 16O, 40Ca, 48Ca (runs/Q4/b3h2, h1nat, h4).
- F-Q5-001 (likely): the estimate behind the 7% for eta_criterion; confirmed at e_dens 8 by F-Q5-004.
- Costs (wall measured, node-hours derived): data/cost_summary.md.

## Open

- Truncated-basis density for NNLOsat: trunch (63537312, running). First part, e_dens 8, e_small 6, not a finding yet: frozen orbitals from it lie 0.16 (16O) and 2.2 MeV (40Ca) below B3, about 5% of the step of B3 from e_small 6 to 8.
- Truncated-basis density in 40Ca at e_small 10 without splitting: truncns (63537373, running).
- Cheap density settings at e_big 14: cheapb (63517735, running; 4 of 36 runs read, 16O with eta_criterion 1e-2 at e_small 8: +0.8 to +3.2 keV, data/cheapb.md; none yet with omega_norm_max 1.0).
- The cheapest density route in one run (truncated MP2 basis, omega_norm_max 1.0, basis matrix from the same run): onerun (63546949, running).
- Iteration (B6): parked. At fixed e_dens a further pass cannot leave the space of the first one (recipe.md, step 7).
