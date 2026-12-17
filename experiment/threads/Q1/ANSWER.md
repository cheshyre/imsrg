Open: the MP2 side is not measured yet (mp2e8, job 63362115, submitted). On the IMSRG(2) side at e_dens 8, none of the nine densities has a negative occupation (F-Q1-002), and the 16O depletion rises monotonically with hardness: particle occupation per isospin is 0.559 / 0.639 / 0.709 / 0.837 for EM1.8 / 2.0 / 2.2 / NNLOsat (F-Q1-003). Confidence: open.

## Supporting findings

- F-Q1-002 (H3, established): 0 negative eigenvalues in 9 IMSRG(2) densities at e8 (16O/40Ca/48Ca B0, 16O B1/B2, 16O B0 for 4 more interactions); smallest 4.3e-8 (DN2LOGO394) to 2.3e-5 (48Ca).
- F-Q1-003 (IMSRG side of H2, established): monotonic rise of 16O hole depletion (p3/2 0.067 -> 0.099) and particle occupation (0.559 -> 0.837) along the hardness series; B1/B2 1.8% below B0 for EM1.8/2.0 (cause: basis or e_big, open).

- F-Q1-001 (G0 + T1-T3 at e6 + GPU = CPU; established, checked 2026-12-17): replicas agree to 9 decimals in energy and 2e-15 in the OBDM; T1 deviations ~3e-9.

Products: `products/Q1/ME_INVENTORY.md` final (2026-12-17, cycle 2). Densities: 9 at e_dens 8 under `products/Q1/densities/` (cycle 3).

## Known so far (not a finding)

- MP2 occupations are not output by the code (`src/HFMBPT.cc`, `GetNaturalOrbitals`); the MP2 side of the comparison needs thread D1's MP2 density.
- The `_OBDM.dat` file is written in the run's own basis (HF for basis=HF, NAT for basis=NAT) without basis coefficients (task Q1-2-C, `src/imsrg++.cc:1410-1423`); MP2-vs-IMSRG(2) comparisons are therefore made in the HF basis at equal emax.
