# Recipe (draft, cycle 10 of Q5)

Working recommendation, likely for EM1.8/2.0: frozen natural orbitals from the MP2 density (B3) at e_big 14, one pass, and extra cost goes into e_small first; an IMSRG(2) density is not needed there. For NNLOsat the IMSRG(2) density gives a better truncated space in 16O, but B3 comes close to the IMSRG(2) hybrid B5 (truncation error within 2 to 5%, Q2 ANSWER; pure B4 stays better, F-Q2-006); in 40Ca the density cuts the truncation error by only 9 to 11% (F-Q2-006). At e_big 14 an e_small of 10 lowers the energy more than an IMSRG(2) density at e_dens 10, for 40Ca with NNLOsat too (F-Q5-005).

The State column uses the status in the thread named under Evidence. Costs are node-hours per run: wall time measured, share of the node derived.

## Steps

| Step | Setting | State | Evidence |
|---|---|---|---|
| 1. Large space | e_big 14, 16 for neutron skins | likely | Q4 ANSWER, F-Q4-005 |
| 2. Density | MP2 in the full e_big space | likely for EM1.8/2.0 energies; open for hard interactions and for the 16O radius | F-Q5-002, D-001 |
| 3. e_dens, if an IMSRG(2) density is used | the density in the truncated MP2 basis (step 3b) at e_dens 10; no composite density | likely that 10 is too small for a density from the HF basis: e_dens 10 -> 12 lowers plain B4 by 103 and 106 keV in 40Ca (e_small 6, 8), 4 and 21 keV in 16O; B5 at e_big 14 (not checked) by 4, 24, 27 keV in 16O and 37, 42, 184 keV in 40Ca at e_small 6, 8, 10. NNLOsat: an MP2 density at e_dens 10 instead of 14 costs 0.4 to 1.6 MeV at e_small 8 (F-Q5-005). The composite density removes most of this loss in 16O, but shows no advantage over the MP2 density for NNLOsat at e_small 8 and 10 (42 to 542 keV higher, offset not measured) and gains at most 56 keV for EM1.8/2.0; left out for its cost, 40Ca not tested | F-Q5-003, F-Q5-007 |
| 3b. Basis of the density, if an IMSRG(2) density is used | the truncated MP2 basis (B2, 14 -> 10) instead of the HF basis at small emax | likely for 16O with EM1.8/2.0: without splitting of Omega it halves the loss from e_small 10 to 8 (28 against 59 keV), as a density at e_dens 12 does at about 10 times the cost; 40Ca gains 32 keV at e_small 8, 2% of its step of 1.3 MeV, and nothing at e_small 10 (0.2 keV). NNLOsat (likely, not checked): energies 251 to 1952 keV below those from the HF-basis density at emax 10; against the MP2 density the step 6 -> 8 shrinks by 48 / 41 / 5% (16O) and 12 / 11 / 2% (40Ca) for pure / hybrid / frozen, so for the recommended frozen form it does not replace a larger e_small (F-Q5-008; e_small 10 running, set tb10) | F-Q5-006, F-Q5-008 |
| 4. Solver settings of the density | `omega_norm_max=1.0`: 42 to 50% fewer commutators at e_dens 8 and 10, energies in the truncated space unchanged within 3.3 keV. Default eta_criterion: 1e-2 saves at most 7% and shifts NNLOsat energies by up to 146 keV. Not without splitting: up to 33 keV in 40Ca | likely (energies at e_big 8; at e_big 14 for EM1.8/2.0, B5, e_small 8: within 0.4 keV, cheapb; eta_criterion 1e-2 there: -11.8 keV in 40Ca at e_small 6) | F-Q5-001, F-Q5-004 |
| 5. Orbitals | frozen (B3): HF reference kept, particle space from the density | likely, for all interactions with the MP2 density: within 29 keV of B2 for EM1.8/2.0 (e_big 14, e_small 6 to 12); for hard interactions 0.02 to 5.3 MeV below B2 at e_small 6 and 8 and within 27 keV of it at e_small 12. Not for the IMSRG(2) density at e_dens 10: there the frozen form lies up to 338 keV above the hybrid in calcium (cause open, Q4 set b45c) | Q4 ANSWER, F-Q4-008, F-Q4-017, F-Q4-018, D-001 |
| 6. Truncation | order by absolute occupation, not by energy | shown (16O, 40Ca) | F-Q4-001 |
| 7. Iterating the density | not used, one pass | likely for iterations at fixed e_dens: a density computed in the truncated space has no entries outside it, so its natural orbitals at e_small = e_dens span the same space (derived); measured: T5 - B2 at e_small 10 is 0.5 keV in 16O and 0.2 keV in 40Ca without splitting. What such a pass can still change is the order inside the space (step 3b). A full iteration (B6) for NNLOsat is running (set b6) | F-Q5-006 |

## Cost (EM1.8/2.0, hw 16; CPU node-hours per run unless marked; layouts in data/cost_summary.md)

| Nucleus | Recommended run 14 -> 8 / 14 -> 10 | Density e_dens 8, CPU / GPU | e_dens 10, CPU / GPU | e_dens 12, CPU / GPU | Density from B2, 14 -> 8 / 14 -> 10 |
|---|---|---|---|---|---|
| 16O | 0.24 / 0.30 | 0.045 / 0.021 | 0.59 / 0.34 | 9.1 / none | 0.32 / 0.72 |
| 40Ca | 0.29 / 0.36 | 0.081 / 0.033 | 1.07 / none | 17.0 / none | 0.43 / 1.24 |
| 48Ca | 0.30 / 0.37 | 0.099 / 0.034 | 1.14 / none | none / 6.7 (slot with 2 GPUs) | 0.45 / 1.32 |

With `omega_norm_max=1.0` the density at e_dens 10 costs 0.20 (16O) and 0.30 (40Ca) GPU node-hours (wall measured, F-Q5-004). The run costs were measured with B2. B3 has the same steps; its Q4 runs at e_small 8 took about the same wall time (16O 57 min, 40Ca 69 min, 48Ca 71 min). CPU and GPU node-hours are different units.

IMSRG(2) density and its basis matrix in one run (B2, 14 -> 10, `omega_norm_max=1.0`), CPU node-hours: 1.10 (40Ca) and 1.20 (48Ca) for EM1.8/2.0, 0.94 (16O) and 1.49 (40Ca) for NNLOsat (wall measured, a quarter node; F-Q5-009). 16O with EM1.8/2.0 was not run this way.

## Gain against cost

At e_big 14, EM1.8/2.0, hw 16, against HF at emax 14 (F-Q5-002; energy errors in keV; data/gain_eb14.md):

| Change | 16O | 40Ca | 48Ca |
|---|---|---|---|
| B2 at e_small 8: error | 201 | 1754 | 2880 |
| e_dens 10 density instead of MP2 (B5 for B2, e_small 8) | -40 | -57 | -8 |
| e_small 10 instead of 8 (B2) | -55 | -1266 | -2255 |

In calcium the larger e_small wins clearly. In 16O no order follows: at e_big 12 and e_dens 12 it is reversed (67 keV from the density, 56 keV from e_small), and the density gain is mostly an equal-space offset of IMSRG(2) (-33 keV at 8 -> 8). D-001 finds no better truncation from the density for EM1.8/2.0 (ratios 0.99 to 1.02 at 8 -> 6). Where e_small is limited by the method, as in IMSRG(3), Q3 decides.

NNLOsat at e_big 14, hw 16 (F-Q5-005; energy changes in keV at e_small 8, pure / hybrid / frozen; data/gain_nnlosat.md):

| Change | 16O | 40Ca |
|---|---|---|
| IMSRG(2) density at e_dens 10 instead of MP2 at 14 | +483 / +443 / +471 | -1846 / -1176 / +206 |
| e_small 10 instead of 8, MP2 density | -388 / -418 / -278 | -11362 / -11525 / -9989 |
| e_small 12 instead of 10, MP2 density | -31 / -32 / -28 | -1506 / -1513 / -1386 |

B3 runs for NNLOsat at e_small 8 / 10 / 12 cost 0.24 / 0.30 / 0.49 (16O) and 0.29 / 0.37 / 0.62 (40Ca) CPU node-hours. So 40Ca with NNLOsat needs e_small 12: the last step is still 1.4 MeV. The energies are not variational; only steps inside one basis are free of a constant offset. In the radius the density changes more than e_small in all six cases, so this order holds for energies only. For many runs with one density, the density route can be cheaper in total (estimate in F-Q5-005).

## What the new code must implement

Needed:
- Frozen natural orbitals (B3): keep the HF holes, diagonalize the particle block of the MP2 density; hybrid (B2) next to them for comparison (F-Q4-002, F-Q4-008, D-001).
- Order by absolute occupation, print signed occupations, and make the treatment of negative ones an explicit choice (F-Q4-001, F-Q4-009).
- Report the basis offset of IMSRG(2) in equal spaces as its own uncertainty (F-Q4-006, F-Q4-013).

Only if the density route is kept:
- Compute the density in the truncated MP2 basis and write that basis in the same run (F-Q5-006). With the present code `write_omega=true` together with `compute_obdm=true` does both: the matrix written by the density run reproduces trace and r^2 of the density in all 4 onerun runs (relative 1e-10), and with `omega_norm_max=1.0` it needs about half the commutators (NNLOsat: about 0.5 to 0.6 of the wall time). Readers move by at most 0.2 keV (EM1.8/2.0) and 11 keV (NNLOsat) (F-Q5-009).
- Write the density together with its orbital coefficients, and read it in a larger space (F-D1-004, F-D1-009). A failed trace check must stop with an error code; normalise the density when it is read (Q3 ANSWER).
- **Avoid one transformation per matrix element.** The present code transforms 190, 322, or 504 operators (e_dens 8, 10, 12) through every Magnus operator. The expectation value is linear in the operator, so applying the adjoint of the truncated commutator chain once should give all elements for roughly the cost of one transformation. This is an idea, not tested.
- Allow fewer Magnus operators for the density (`omega_norm_max=1.0`): 42 to 50% fewer commutators at e_dens 8 and 10 (F-Q5-004). Use such a density for the basis only, not its energy.
- Stop with an error code when the trace check of a density fails: build e8c2cef ended with rc 0 and no energy (F-Q5-004).
- Do not let the density space limit the orbital space: 40Ca loses about 0.1 MeV at e_dens 10 against 12 (F-Q5-003).
