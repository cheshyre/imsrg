At emax 8 and 10 (HF basis), the MP2 density is the one that misbehaves: it has negative occupations in 5 of 11 nucleus-interaction pairs at e8 (down to -5.9e-3, 16O NNLOsat) and in 16O EM1.8/2.0 from e10 on, while IMSRG(2) has none in any density checked (11 pairs at e8, 10 densities at e10); MP2 underestimates the particle occupation by a nucleus- and interaction-dependent factor (EM1.8/2.0 protons: 16O 0.72, 40Ca 0.83, 48Ca 0.89) that does not change from e8 to e10 (within 0.003), rises with hardness at e8 (16O 0.72 -> 1.00 for NNLOsat), and has its largest per-orbit differences (0.01-0.04) in near-Fermi hole orbits; subspace angles are not measured yet. Confidence: established at e8 and e10 for EM1.8/2.0 (F-Q1-004..006); the hardness trend is likely (e8 only); subspaces open.

## Supporting findings

- F-Q1-006 (H1, H2 vs space; established 2026-12-18): EM1820 Npart ratio MP2/IMSRG(2), protons e8 -> e10: 16O 0.723 -> 0.724, 40Ca 0.827 -> 0.827, 48Ca 0.891 -> 0.888; max |dn| stays in the l0 j1/2 proton k1 orbit (40Ca 0.034, 48Ca 0.013); IMSRG(2) 16O hardness series moves <= 0.0034 in Npart e8 -> e10; GPU = CPU at e10 (OBDM 1e-15).

- F-Q1-005 (H3, space; established 2026-12-17): 16O EM1820 MP2/IMSRG(2) depletion ratio 0.723 (e8) -> 0.724 (e10); MP2 negatives (p1/2, p+n) 0 / 4 / 18 at e8 / e10 / e12, most negative -4.2e-5; IMSRG(2) e10 none.
- F-Q1-004 (H1, H2, H3; established 2026-12-17 at emax 8, hw 16; the trend with hardness is likely): MP2 negatives 5/11 (16O EM2020, EM2220, NNLOsat, DN2LOGO394; 40Ca NNLOsat), IMSRG(2) 0/11; depletion ratio MP2/IMSRG(2), protons: 16O 0.72/0.77/0.81/1.00/0.91, 40Ca 0.83/0.88/0.92/1.11/1.05 (EM1820/EM2020/EM2220/NNLOsat/DN2LOGO394); emax 8 only.

- F-Q1-002 (H3, established): 0 negative eigenvalues in 9 IMSRG(2) densities at e8 (16O/40Ca/48Ca B0, 16O B1/B2, 16O B0 for 4 more interactions); smallest 4.3e-8 (DN2LOGO394) to 2.3e-5 (48Ca).
- F-Q1-003 (IMSRG side of H2, established): monotonic rise of 16O hole depletion (p3/2 0.067 -> 0.099) and particle occupation (0.559 -> 0.837) along the hardness series; B1/B2 1.8% below B0 for EM1.8/2.0 (cause: basis or e_big, open).

- F-Q1-001 (G0 + T1-T3 at e6 + GPU = CPU; established, checked 2026-12-17): replicas agree to 9 decimals in energy and 2e-15 in the OBDM; T1 deviations ~3e-9.

Products: `products/Q1/ME_INVENTORY.md` final (2026-12-17, cycle 2). Densities under `products/Q1/densities/`: 23 at e_dens 8 (16O/40Ca/48Ca EM1820 B0+B2, 16O B1, 16O and 40Ca B0+B2 for 4 more interactions), 10 at e_dens 10 (16O/40Ca/48Ca EM1820 B0+B2; 16O B0 EM2020, EM2220, NNLOsat, DN2LOGO394 on GPU; cycles 6-7).

## Known so far (not a finding)


- MP2 densities come from D1's writer (build e0f6d48), in the HF basis of the full emax space.
- Subspace angles at e_small 4, 6 from Q1-4-D (3.8-40 deg) are not used: builds differ and sign alignment failed; same-build rerun b0e8sb is queued.
- The `_OBDM.dat` file is written in the run's own basis (HF for basis=HF, NAT for basis=NAT) without basis coefficients (task Q1-2-C, `src/imsrg++.cc:1410-1423`); MP2-vs-IMSRG(2) comparisons are therefore made in the HF basis at equal emax.
