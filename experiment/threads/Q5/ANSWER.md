Likely, for EM1.8/2.0: one pass with frozen natural orbitals from the MP2 density (B3) at e_big 14, and extra cost goes into e_small, at 0.24 / 0.29 / 0.30 CPU node-hours per run for 14 -> 8 and 0.30 / 0.36 / 0.37 for 14 -> 10 (16O / 40Ca / 48Ca, measured with B2); for NNLOsat in 40Ca the larger e_small also lowers the energy more than an IMSRG(2) density at e_dens 10 (likely); whether a composite density or one computed in the truncated MP2 basis gives a better space, whether either pays for hard interactions and the energies obtained with cheaper solver settings are open.

Recipe with costs and the list for the new code: knowledge/recipe.md.

## Supporting findings

- F-Q5-006 (likely; numbers checked, claim narrowed after the check): EM1.8/2.0, e_big 14: the density from the truncated B2 basis (14 -> 10) gives hybrid energies 7 to 107 keV below the density from the HF basis at emax 10. The equal-space offset between bases is 33 to 80 keV, so a better space is not shown. In calcium e_small 10 lowers the energy 12 and 27 times more than this density does.
- F-Q5-007 (likely, e_small 8 only, not checked): 16O, e_big 14: the composite density cuts the change from e_dens 8 to 10 by about a factor 10 (EM1.8/2.0 18 to 21 keV, NNLOsat 0.24 to 0.35 MeV). For NNLOsat its energy lies 0.09 to 0.54 MeV above the MP2 basis; the steps in e_small, which decide, are running.
- F-Q5-005 (likely; numbers checked, claim narrowed after the check): energies, NNLOsat, e_big 14, e_small 8: going to e_small 10 lowers the energy by 0.28 to 0.42 MeV (16O) and 10.0 to 11.5 MeV (40Ca); the IMSRG(2) density at e_dens 10 instead of the MP2 density at 14 raises it by 0.44 to 0.48 MeV in 16O and changes it by -1.8 to +0.2 MeV in 40Ca.
- F-Q5-003 (likely; numbers checked, claim narrowed after the check): EM1.8/2.0, plain B4: e_dens 10 -> 12 lowers the energy by 103 and 106 keV in 40Ca and by 4 and 21 keV in 16O (e_small 6, 8). The MP2 basis loses the same in 40Ca, so the cut of the space matters, not the density method. B5 at e_big 14 loses 4, 24, 27 keV in 16O and 37, 42, 184 keV in 40Ca at e_small 6, 8, 10 (not checked).
- F-Q5-004 (likely; EM1.8/2.0 checked, NNLOsat not): at e_dens 8, omega_norm_max 1.0 saves 42 to 49% of the commutators of a density run in 16O and 40Ca and leaves the e_small 6 subspace unchanged within 1.4e-7 nucleons; a looser eta_criterion saves at most 7%. Energies in the truncated space are pending.
- F-Q5-002 (likely; numbers checked, claim narrowed after the check): in 40Ca and 48Ca at e_big 14, e_small 8 -> 10 lowers the energy by 1266 and 2255 keV, the IMSRG(2) density (e_dens 10, B5 for B2) by 57 and 8 keV. In 16O no order follows from the data.
- Q4's answer (likely): B3 for all interactions with MP2 densities; it agrees with B2 without truncation and lies below it for hard interactions at e_small 6 and 8.
- D-001 (director, likely): for EM1.8/2.0 the IMSRG(2) density gives no better truncation; for NNLOsat in 16O it halves the truncation error, and frozen MP2 orbitals come within 2 to 10% of B5.
- B3 against B2 at e_big 14, EM1.8/2.0 (measured energies, differences derived, not checked): -7, +3, +15 keV at e_small 6 and -28, -23, -10 keV at e_small 8 in 16O, 40Ca, 48Ca (runs/Q4/b3h2, h1nat, h4).
- F-Q5-001 (likely): the estimate behind the 7% for eta_criterion; confirmed at e_dens 8 by F-Q5-004.
- Costs (wall measured, node-hours derived): data/cost_summary.md.

## Open

- Composite density, steps in e_small: comp (63517842, running). 40Ca (compca) is prepared, not submitted.
- Truncated-basis density: control without splitting of Omega (truncns, 63537373) and NNLOsat (trunch, 63537312), both pending.
- Cheaper solver settings, energies: cheapb (63517735), cheapr (63519856), both after cheapd (63517522).
- Iteration (B6): parked.
