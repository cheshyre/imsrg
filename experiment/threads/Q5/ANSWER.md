Open: for IMSRG(2) the cheapest recipe is so far B2 (MP2 density, HF reference, e_big 14) with a larger e_small, because the step from e_small 8 to 10 gains as much as the e_dens 10 IMSRG(2) density in 16O and 14 times more in 40Ca, for about a tenth of the cost or less; the needed e_dens, the value of iterating, and whether the gain of the density is a better space are not answered. Confidence: open.

Recipe draft with costs and the list for the new code: knowledge/recipe.md.

## Supporting findings

- F-Q5-001 (likely, not checked, derived estimate): a looser eta_criterion saves at most 7% of the commutators of a density run.
- Costs (wall measured, node-hours derived): data/density_costs.csv (44 density runs), data/nat_costs.csv (12 runs). The comparison in the first line is derived from Q2's error table, with errors at e_big 10 and 12 and natural-orbital costs at e_big 14. It is not checked.

## Open

- e_dens 8, 10, 12: queued in Q2 (p14o, p14ca, p14c48).
- Cheaper densities: sets cheapd and cheapb, prepared, not submitted.
- Density from a truncated B2 basis: next set. Iteration (B6): parked.
