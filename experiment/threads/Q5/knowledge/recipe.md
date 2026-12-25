# Recipe (final, cycle 13 of Q5, 2026-12-23; one number to be noted at 2026-12-25T13Z)

Recommendation, likely: one pass with frozen natural orbitals from the MP2 density (B3) at e_big 14, and extra cost goes into e_small. No IMSRG(2) density is needed for EM1.8/2.0, and for NNLOsat it gains less than the next step in e_small. Iterating the density does not help where it was tested (step 7). Exception: a direct IMSRG(3)-N7 run limited to e_small 6 or 8 for NNLOsat in 40Ca, where an IMSRG(2) density is worth one run (table below). For the energy alone, the route E(IMSRG(2), large e_small) + dE_N7(small e_small) with B3 avoids the density (table below).

## Which recipe for which e_small

| Case | Recipe | Evidence |
|---|---|---|
| e_small 10 or more is affordable (IMSRG(2)) | B3, MP2 density in the full space. EM1.8/2.0: e_small 10, the step 10 -> 12 is then -4 / -113 / -246 keV in 16O / 40Ca / 48Ca. NNLOsat: e_small 10 for 16O (step 10 -> 12: -28 keV), 12 for 40Ca (step 10 -> 12: -1386 keV) | Q4 ANSWER, F-Q5-005; runs/Q4/{hard10,hard12,ca48b3,ca40h} |
| e_small limited to 6 or 8 (IMSRG(3)), EM1.8/2.0 | B3 as well, no IMSRG(2) density: the IMSRG(3)-N7 correction does not converge faster with it (Q3: likely no). B3 at e_big 14 (B3x14) behaves like B2 and B5x14 in 16O (steps e6 -> e8 of dE_N7 below 0.004 MeV; gain of the density bases in energy at most about 0.06 MeV; F-Q3-021, addendum of cycle 27, checked) | Q3 ANSWER, D-001 |
| e_small limited to 6 or 8 (IMSRG(3)), NNLOsat, 16O | B3: at e_small 6 it gives 96% ((4,12)) and 89% ((6,9)) of the gain of the IMSRG(2) hybrid B5 over B2 in E(N7). At (4,9) B3 is within 0.08 MeV of B5 (F-Q3-023). B4 is 1.2 MeV below B1 at e_small 6, at most 45 keV at e_small 8, and gives up the HF reference | Q3 ANSWER, F-Q3-020, F-Q3-023, D-002 |
| e_small limited to 6 or 8 (IMSRG(3)), NNLOsat, 40Ca, direct N7 run | an IMSRG(2) density is worth one run. At (4,9), e_big 10, B5 lies 1.79 (e_small 6) and 0.48 MeV (e_small 8) below B3 in E(N7); B3 keeps 76 and 72% of the gain of B5 over B2 (F-Q3-023, numbers checked). In IMSRG(2) at e_big 14 the frozen form gains 2.2 MeV at e_small 6 and 1.3 MeV at e_small 8 from the density of step 3b, for 1.49 CPU node-hours once. B4 is lowest (8.0 and 2.1 MeV below B1 in E(N7)) but gives up the HF reference. E(N7) still falls by 40 to 46 MeV from e_small 6 to 8, so neither choice is converged | F-Q3-023, F-Q5-008, F-Q5-009 |
| e_small limited by IMSRG(3), NNLOsat or EM1.8/2.0, only the energy wanted (route, likely) | B3 with the MP2 density: E(IMSRG(2)) at e_small 10 or 12 plus dE_N7 = E(N7) - E(IMSRG(2)) from a small e_small, both with the same splitting scheme. From e_small 6 only at the three-body space (4,9); at (6,9) and larger from e_small 8, because at (6,9) the step of dE_N7 from 6 to 8 is already -0.275 MeV in B3 (limit 0.3 MeV). Tests passed: 40Ca at e_big 14, (4,9), the route misses the direct e_small 10 run by 0.117 (from e6) and 0.027 MeV (from e8) with B3x14, and by 0.198 / 0.069 MeV with the frozen form from Q5's density; unsplit B3 at (4,9) step +0.031 MeV; 16O with the three-body space growing with e_small -0.043 MeV. All of these are NNLOsat; for EM1.8/2.0 the step of dE_N7 from e_small 6 to 8 is below 0.004 MeV in B3x14 (16O, F-Q3-021), but no route miss was measured. 40Ca at e_big 10, (6,9) (Q3, cycle 33): the route from e_small 8 misses the direct e_small 10 run by 0.051 MeV with B3 (B2 0.004, B1 0.044, B5 0.070), and from e_small 6 by 0.326 MeV with B3, so e_small 6 is not recommended at (6,9); B4 not run at e_small 10 (runs/Q3/q3-ca69-e10, q3-nnlo-e10, q3-ca-69, q3-ca-nnlo2; B3 values reread from out.txt in Q5 cycle 14). Not shown to be cheaper than a direct run at e_small 8 | D-003 (checked, addendum of cycle 9), F-Q3-020, F-Q3-023 (addendum of cycle 33, checked) |
| e_small 4 | an IMSRG(2) density still pays for NNLOsat: B5 lies 0.5 MeV below B3 in 16O | D-002 |

The State column uses the status in the thread named under Evidence. Costs are node-hours per run: wall time measured, share of the node derived.

## Steps

| Step | Setting | State | Evidence |
|---|---|---|---|
| 1. Large space | e_big 14, 16 for neutron skins | likely | Q4 ANSWER, F-Q4-005 |
| 2. Density | MP2 in the full e_big space | likely for EM1.8/2.0 energies; open for hard interactions and for the 16O radius | F-Q5-002, D-001 |
| 3. e_dens, if an IMSRG(2) density is used | the density in the truncated MP2 basis (step 3b) at e_dens 10; no composite density | likely that 10 is too small for a density from the HF basis: e_dens 10 -> 12 lowers plain B4 by 103 and 106 keV in 40Ca (e_small 6, 8), 4 and 21 keV in 16O; B5 at e_big 14 (not checked) by 4, 24, 27 keV in 16O and 37, 42, 184 keV in 40Ca at e_small 6, 8, 10. NNLOsat: an MP2 density at e_dens 10 instead of 14 costs 0.4 to 1.6 MeV at e_small 8 (F-Q5-005). The composite density removes most of this loss in 16O, but shows no advantage over the MP2 density for NNLOsat at e_small 8 and 10 (42 to 542 keV higher, offset not measured) and gains at most 56 keV for EM1.8/2.0; left out for its cost, 40Ca not tested | F-Q5-003, F-Q5-007 |
| 3b. Basis of the density, if an IMSRG(2) density is used | the truncated MP2 basis (B2, 14 -> 10) instead of the HF basis at small emax | likely for 16O with EM1.8/2.0: without splitting of Omega it halves the loss from e_small 10 to 8 (28 against 59 keV), as a density at e_dens 12 does at about 10 times the cost; 40Ca gains 32 keV at e_small 8, 2% of its step of 1.3 MeV, and nothing at e_small 10 (0.2 keV). NNLOsat (likely): at e_small 6 and 8 energies 251 to 1952 keV below those from the HF-basis density at emax 10; against the MP2 density the steps 6 -> 8 / 8 -> 10 shrink by 5 / 18% (16O) and 2 / 15% (40Ca) in the frozen form, by 12 to 60% in the pure and hybrid forms, so it does not replace a larger e_small; in 40Ca 0.1 to 0.3 MeV of the shorter 8 -> 10 step is a higher energy at e_small 10 (F-Q5-008) | F-Q5-006, F-Q5-008 |
| 4. Solver settings of the density | `omega_norm_max=1.0`: 42 to 50% fewer commutators at e_dens 8 and 10, energies in the truncated space unchanged within 3.3 keV. Default eta_criterion: 1e-2 saves at most 7% and shifts NNLOsat energies by up to 146 keV. Not without splitting: up to 33 keV in 40Ca | likely (energies at e_big 8; at e_big 14 for EM1.8/2.0, B5, e_small 8: within 0.4 keV, cheapb; eta_criterion 1e-2 there: -11.8 keV in 40Ca at e_small 6) | F-Q5-001, F-Q5-004 |
| 5. Orbitals | frozen (B3): HF reference kept, particle space from the density | likely, for all interactions with the MP2 density: within 29 keV of B2 for EM1.8/2.0 (e_big 14, e_small 6 to 12); for hard interactions 0.02 to 5.3 MeV below B2 at e_small 6 and 8 and within 27 keV of it at e_small 12. With an IMSRG(2) density the frozen form needs the density from step 3b: at e_small 8 with EM1.8/2.0 it lies 2 (40Ca) and 4 keV (48Ca) above the hybrid, against 100 and 338 keV with the density from the HF basis at e_dens 10 | Q4 ANSWER, F-Q4-008, F-Q4-017, F-Q4-018, D-001, F-Q5-008 |
| 6. Truncation | order by absolute occupation, not by energy | shown (16O, 40Ca) | F-Q4-001 |
| 7. Iterating the density | not used, one pass | likely: for NNLOsat (16O, 40Ca, hybrid form, e_dens 10) a second pass shifts the energies at e_small 6 and 8 by +15 to +74 keV, at most 0.6% of the step 6 -> 8 (limit 5%; against the smaller step 8 -> 10 it is 4.6% in 16O and 0.8% in 40Ca at e_small 8), for 0.83 (16O) and 1.39 (40Ca) CPU node-hours more. At fixed e_dens a pass only changes the order and mixing inside the space of the first one; iteration at a larger e_dens, in the frozen form, or for EM1.8/2.0 is not tested | F-Q5-010, F-Q5-006 |

## Cost (hw 16, e_big 14)

Recommended run, B3 with the MP2 density, everything included (3N read, HF, density, normal ordering, IMSRG(2)). CPU node-hours per run: wall time measured (time.txt), a quarter node with 32 threads.

| Interaction | Nucleus | e_small 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|
| EM1.8/2.0 | 16O | 0.23 | 0.24 | 0.30 | 0.50 |
| EM1.8/2.0 | 40Ca | 0.28 | 0.29 | 0.35 | 0.60 |
| EM1.8/2.0 | 48Ca | 0.28 | 0.30 | 0.37 | 0.63 |
| NNLOsat | 16O | 0.23 | 0.24 | 0.30 | 0.49 |
| NNLOsat | 40Ca | 0.28 | 0.29 | 0.37 | 0.62 |

Runs: runs/Q4/{b3h2,hard10,hard12,ca40h,ca48b3}, *_B3_eb14_es*. NNLOsat in 48Ca was not run. Four runs share a node; a single run alone on a node costs more.

Extra cost of an IMSRG(2) density, EM1.8/2.0 (layouts in data/cost_summary.md; CPU and GPU node-hours are different units):

| Nucleus | HF basis, e_dens 8, CPU / GPU | e_dens 10, CPU / GPU | e_dens 12, CPU / GPU | From B2, 14 -> 8 / 14 -> 10, CPU |
|---|---|---|---|---|
| 16O | 0.045 / 0.021 | 0.59 / 0.34 | 9.1 / none | 0.32 / 0.72 |
| 40Ca | 0.081 / 0.033 | 1.07 / none | 17.0 / none | 0.43 / 1.24 |
| 48Ca | 0.099 / 0.034 | 1.14 / none | none / 6.7 (slot with 2 GPUs) | 0.45 / 1.32 |

With `omega_norm_max=1.0` the density at e_dens 10 costs 0.20 (16O) and 0.30 (40Ca) GPU node-hours (wall measured, F-Q5-004).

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
- An iteration loop has no support in the data: one pass is enough at e_dens 10 in the hybrid form (NNLOsat, 16O, 40Ca; F-Q5-010).
- Do not let the density space limit the orbital space: 40Ca loses about 0.1 MeV at e_dens 10 against 12 (F-Q5-003).
