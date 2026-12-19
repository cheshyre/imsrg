# Recipe (draft, cycle 1 of Q5)

Working recommendation, open: for IMSRG(2) energies use MP2 natural orbitals with the HF reference (B2) and spend extra cost on e_small first; the IMSRG(2) density (B5) can be worth its cost only if e_small cannot be raised, and its gain is not yet shown to be a better space.

The State column uses the status in the thread named under Evidence. Costs are node-hours per run: wall time measured, share of the node derived.

## Steps

| Step | Setting | State | Evidence |
|---|---|---|---|
| 1. Large space | e_big 14, 16 for neutron skins | likely | Q4 ANSWER, F-Q4-005 |
| 2. Density | MP2; the IMSRG(2) density in the HF basis as an option | open | F-Q2-002, F-Q2-003 |
| 3. e_dens, if the IMSRG(2) density is used | 8 or 10 | open: the series is queued in Q2 (p14o, p14ca, p14c48) | none yet |
| 4. Solver settings of the density | defaults; a looser eta_criterion saves at most 7% | likely (estimate) | F-Q5-001 |
| 5. Orbitals | hybrid with HF reference (B2, B5); frozen (B3) as the candidate for hard interactions | likely / open | Q4 ANSWER, F-Q4-008 |
| 6. Truncation | order by absolute occupation, not by energy | shown (16O, 40Ca) | F-Q4-001 |
| 7. Iterating the density | not used | open, parked | none |

## Cost (EM1.8/2.0, hw 16; data/density_costs.csv, data/nat_costs.csv)

| Nucleus | Density e_dens 8, CPU / GPU | e_dens 10, CPU / GPU | e_dens 12, CPU | B1/B2 run 14 -> 8, CPU | 14 -> 10, CPU |
|---|---|---|---|---|---|
| 16O | 0.045 / 0.021 | 0.59 / 0.34 | 9.1 | 0.24 | 0.30 |
| 40Ca | 0.081 / 0.033 | 1.07 / not run | 17.0 | 0.29 | 0.36 |
| 48Ca | 0.099 / 0.034 | 1.14 / not run | not run on CPU | 0.30 | 0.37 |

48Ca with B2 at other sizes (runs/Q4/h4, h4e12; CPU node-hours per run): e_big 12 costs 0.16 (e_small 8) and 0.25 (10); e_big 16 costs 0.61 and 0.66. e_small 12 costs 1.0 at e_big 14 and 1.5 at e_big 16, but there each run held half a node instead of a quarter, so part of that step is the layout.

CPU and GPU node-hours are different units. The e_dens 12 runs held half a node each, so their cost per run depends on that layout.

## Gain against cost

Errors against the large-space HF result (16O emax 14, 40Ca emax 12), from Q2's data/table_all.md; differences derived. Added costs come from the table above, where the natural-orbital runs are at e_big 14 and not at the e_big of the errors.

| Change | 16O, error in MeV | 40Ca, error in MeV |
|---|---|---|
| B2 to B5 at e_big = e_dens = 10, e_small 8 | 0.219 to 0.161, plus 0.59 CPU node-hours | 1.814 to 1.724, plus 1.07 |
| B2, e_small 8 to 10, at e_big 12 | 0.207 to 0.151, plus 0.06 CPU node-hours | 1.717 to 0.466, plus 0.07 |

So in IMSRG(2), raising e_small by 2 gains as much (16O) or 14 times more (40Ca) than the e_dens 10 density, for about a tenth of its cost or less. The density route can pay if e_dens 8 is enough (it costs about as much as the step in e_small), or where e_small is limited by the method, as in IMSRG(3); there Q3 has no verdict yet. Whether the 16O gain is a better space or a basis offset of IMSRG(2) waits for Q2's equal-space runs (s8im, s12im).

## What the new code must implement

Needed:
- Orbitals that keep the HF reference energy: hybrid (B2), and frozen natural orbitals (B3) next to them (F-Q4-002, F-Q4-008).
- Order by absolute occupation, print signed occupations, and make the treatment of negative ones an explicit choice (F-Q4-001, F-Q4-009).
- Report the basis offset of IMSRG(2) in equal spaces as its own uncertainty (F-Q4-006, F-Q4-013).

Only if the density route is kept:
- Write the density together with its orbital coefficients, and read it in a larger space (F-D1-004, F-D1-009). A failed trace check must stop with an error code; normalise the density when it is read (Q3 ANSWER).
- **Avoid one transformation per matrix element.** The present code transforms 190, 322, or 504 operators (e_dens 8, 10, 12) through every Magnus operator. The expectation value is linear in the operator, so applying the adjoint of the truncated commutator chain once should give all elements for roughly the cost of one transformation. This is an idea, not tested.
- Allow fewer Magnus operators for the density (`omega_norm_max`). The test is prepared, not run.
