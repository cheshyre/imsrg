Likely, for EM1.8/2.0: one pass with frozen natural orbitals from the MP2 density (B3) at e_big 14, and extra cost goes into e_small, at 0.24 / 0.29 / 0.30 CPU node-hours per run for 14 -> 8 and 0.30 / 0.36 / 0.37 for 14 -> 10 (16O / 40Ca / 48Ca, measured with B2); whether an IMSRG(2) density is worth its cost for hard interactions such as NNLOsat, the density space it needs, and cheaper densities are open.

Recipe with costs and the list for the new code: knowledge/recipe.md.

## Supporting findings

- F-Q5-002 (likely; numbers checked, claim narrowed after the check): in 40Ca and 48Ca at e_big 14, e_small 8 -> 10 lowers the energy by 1266 and 2255 keV, the IMSRG(2) density (e_dens 10, B5 for B2) by 57 and 8 keV. In 16O no order follows from the data.
- D-001 (director, likely): for EM1.8/2.0 the IMSRG(2) density gives no better truncation; for NNLOsat in 16O it halves the truncation error, and frozen MP2 orbitals come within 2 to 10% of B5.
- B3 against B2 at e_big 14, EM1.8/2.0 (measured energies, differences derived, not checked): -7, +3, +15 keV at e_small 6 and -28, -23, -10 keV at e_small 8 in 16O, 40Ca, 48Ca (runs/Q4/b3h2, h1nat, h4).
- F-Q5-001 (likely, derived estimate, not checked): a looser eta_criterion saves at most 7% of the commutators of a density run.
- Costs (wall measured, node-hours derived): data/cost_summary.md.

## Open

- Density space: e_dens 8 and 12 at e_big 14 in Q2 (p14o, p14ca); composite density in Q5 (comp, 63517842).
- Cheaper densities: cheapd, cheapb; from a truncated B2 basis: trunc.
- Iteration (B6): parked.
