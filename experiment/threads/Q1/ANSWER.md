Open: no MP2-vs-IMSRG(2) comparison yet; the validated pipeline (gate G0 passed, F-Q1-001) is producing the e_dens 8 densities, and e_dens 10/12 and the hardness series are queued. Confidence: open.

## Supporting findings

- F-Q1-001 (G0 + T1-T3 at e6 + GPU = CPU; likely; first check rejected the word "bit-for-bit", corrected, re-check pending): replicas agree to 9 decimals in energy and 2e-15 in the OBDM; T1 deviations ~3e-9.

Products: `products/Q1/ME_INVENTORY.md` final (2026-12-17, cycle 2). Densities under `products/Q1/densities/` after G0 and T1-T3 pass.

## Known so far (not a finding)

- MP2 occupations are not output by the code (`src/HFMBPT.cc`, `GetNaturalOrbitals`); the MP2 side of the comparison needs thread D1's MP2 density.
- The `_OBDM.dat` file is written in the run's own basis (HF for basis=HF, NAT for basis=NAT) without basis coefficients (task Q1-2-C, `src/imsrg++.cc:1410-1423`); MP2-vs-IMSRG(2) comparisons are therefore made in the HF basis at equal emax.
