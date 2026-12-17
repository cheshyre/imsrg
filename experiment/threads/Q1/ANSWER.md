At emax 8 (HF basis), the MP2 density is the one that misbehaves: it has negative occupations in 5 of 11 nucleus-interaction pairs (down to -5.9e-3, 16O NNLOsat) while IMSRG(2) has none, and the MP2/IMSRG(2) ratio of the total depletion rises with hardness from 0.72 (16O EM1.8/2.0) past 1 (40Ca NNLOsat 1.11), with the largest per-orbit differences (0.02-0.04) in near-Fermi hole orbits; subspace angles and the emax dependence are not measured yet. Confidence: established at emax 8 (F-Q1-004); the hardness trend is likely; subspaces open.

## Supporting findings

- F-Q1-004 (H1, H2, H3; established 2026-12-17 at emax 8, hw 16; the trend with hardness is likely): MP2 negatives 5/11 (16O EM2020, EM2220, NNLOsat, DN2LOGO394; 40Ca NNLOsat), IMSRG(2) 0/11; depletion ratio MP2/IMSRG(2), protons: 16O 0.72/0.77/0.81/1.00/0.91, 40Ca 0.83/0.88/0.92/1.11/1.05 (EM1820/EM2020/EM2220/NNLOsat/DN2LOGO394); emax 8 only.

- F-Q1-002 (H3, established): 0 negative eigenvalues in 9 IMSRG(2) densities at e8 (16O/40Ca/48Ca B0, 16O B1/B2, 16O B0 for 4 more interactions); smallest 4.3e-8 (DN2LOGO394) to 2.3e-5 (48Ca).
- F-Q1-003 (IMSRG side of H2, established): monotonic rise of 16O hole depletion (p3/2 0.067 -> 0.099) and particle occupation (0.559 -> 0.837) along the hardness series; B1/B2 1.8% below B0 for EM1.8/2.0 (cause: basis or e_big, open).

- F-Q1-001 (G0 + T1-T3 at e6 + GPU = CPU; established, checked 2026-12-17): replicas agree to 9 decimals in energy and 2e-15 in the OBDM; T1 deviations ~3e-9.

Products: `products/Q1/ME_INVENTORY.md` final (2026-12-17, cycle 2). Densities under `products/Q1/densities/`: 23 at e_dens 8 (16O/40Ca/48Ca EM1820 B0+B2, 16O B1, 16O and 40Ca B0+B2 for 4 more interactions), 2 at e_dens 10 (16O EM1820 B0, B2; cycle 6).

## Known so far (not a finding)

- e10 (Q1-6-C, not yet a finding): 16O EM1820 MP2/IMSRG(2) depletion ratio 0.724 (p) / 0.729 (n) at e10, the same as at e8; MP2 Npart changes by +0.0004 (16O), +0.004 (40Ca), +0.008 (48Ca) from e8 to e10. 16O EM1820 MP2 gets small negative eigenvalues at e10 (4, down to -2.2e-5) and e12 (18, down to -4.2e-5), none at e8; IMSRG(2) B0 e10 has none. Runs: runs/Q1/mp2e10/*, runs/Q1/d10/O16_EM1820_B0_ebig10_edens10.

- MP2 densities come from D1's writer (build e0f6d48), in the HF basis of the full emax space.
- Subspace angles at e_small 4, 6 from Q1-4-D (3.8-40 deg) are not used: builds differ and sign alignment failed; same-build rerun b0e8sb is queued.
- The `_OBDM.dat` file is written in the run's own basis (HF for basis=HF, NAT for basis=NAT) without basis coefficients (task Q1-2-C, `src/imsrg++.cc:1410-1423`); MP2-vs-IMSRG(2) comparisons are therefore made in the HF basis at equal emax.
