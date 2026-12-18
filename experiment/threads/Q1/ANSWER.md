MP2 natural orbitals select nearly the same subspace as IMSRG(2) ones for EM1.8/2.0 and fail for NNLOsat: at e_small 6 and emax 10 the MP2 subspace misses 1.3e-4 (16O) and 2.0e-3 (40Ca) particles of IMSRG(2) occupation for EM1.8/2.0, but 2.4e-2 and 5.8e-2 for NNLOsat, and for NNLOsat the loss does not fall at e_small 8 (2.5e-2 and 6.4e-2), where most of it arises because the code drops orbits with negative MP2 occupation first (ordering by absolute occupation leaves 1.0e-3 and 9.6e-3). Confidence: established at hw 16 for the subspaces at e_small 6 and emax 8 (F-Q1-007) and for the EM1.8/2.0 occupations at emax 8 and 10 (F-Q1-004 to F-Q1-006), likely for the hard interactions at emax 10 (F-Q1-008) and for 16O EM1.8/2.0 at emax 12 (F-Q1-010).

Scope: HF basis, emax 8 and 10 (emax 12 for 16O EM1.8/2.0), hw 16 (the IMSRG(2) side also at hw 12 to 20 for 16O at emax 8). The loss is the IMSRG(2) occupation that the MP2-selected orbits miss, compared with the best subspace of the same size. It takes IMSRG(2) as the reference: for the hard interactions an error of IMSRG(2) itself is not excluded. e_small 10 is measured for 16O EM1.8/2.0 only (2.2e-4).

How the difference scales:

- **Nucleus:** for EM1.8/2.0 MP2 gives too few particles above the Fermi level; the proton ratio MP2/IMSRG(2) is 0.72 in 16O, 0.83 in 40Ca, and 0.89 in 48Ca, and changes by at most 0.003 from emax 8 to 10.
- **Hardness:** in 16O the ratio rises from 0.72 (EM1.8/2.0) to 1.00 (NNLOsat) at emax 8, so the total depletion looks best where the subspace is worst.
- **Space:** the loss at e_small 6 grows from emax 8 to 10 in 16O for all five interactions, by 1.2 to 1.9 times, and in 40Ca by 1.0 (EM1.8/2.0) to 2.2 times (NNLOsat); the loss of plain HF orbitals grows by 1.5 to 2.0 times. The NNLOsat growth comes from the ordering in 16O (1.67 times signed, 1.06 absolute), but only about half of it in 40Ca (2.23 signed, 1.90 absolute, 1.68 with the best choice among the MP2 orbits). For 16O EM1.8/2.0 the depletion ratio is unchanged up to emax 12 (0.724).
- **Frequency:** in 16O at emax 8 the summed IMSRG(2) particle occupation changes by at most 1.3% between hw 12 and 20 (NNLOsat: 0.2% between hw 12 and 16); single orbits change more, up to 6% (F-Q1-009). The MP2 side at other hw is not measured yet.
- **Negative occupations:** MP2 has them in 5 of 11 cases at emax 8, and in all 8 hard-interaction cases and 16O EM1.8/2.0 at emax 10 (down to -1.1e-2, 16O NNLOsat); in 16O EM1.8/2.0 they keep growing to emax 12 (18 of them, down to -4.2e-5). No IMSRG(2) density checked has any.
- **Ordering:** negative MP2 occupations cost most where few particles are left to discard. At emax 10 and e_small 8 ordering by absolute instead of signed occupation lowers the NNLOsat loss 25 times in 16O and 6.6 times in 40Ca; for 16O EM1.8/2.0 it matters at e_small 10 (6.4 times, but only 1.9e-4 particles). It is not always better (40Ca EM2.2/2.0 at e_small 8: 6% worse). At emax 8 and e_small 6, and in 40Ca at emax 10 and e_small 6, most of the NNLOsat loss is in the orbitals themselves.
- **Against plain HF orbitals:** MP2 orbitals lose less in every case measured.

## Supporting findings

- F-Q1-010 (H3, H4, space; likely): 16O EM1.8/2.0 at emax 12, e_small 4 to 10.
- F-Q1-009 (H2, IMSRG(2) side; likely; numbers checked): occupations of 16O at emax 8 for five interactions at three frequencies each.
- F-Q1-008 (H4, H2, space; likely): loss at emax 10 for 11 pairs, e_small 4, 6, 8, with signed and absolute ordering; growth of the negative MP2 occupations from emax 8 to 10.
- F-Q1-007 (H4, H2; established 2026-12-18 at hw 16): loss and angles at emax 8 for 11 pairs and at emax 10 for EM1.8/2.0. Most of the NNLOsat error at emax 8 comes from the particle-hole part of the MP2 density.

- F-Q1-006 (H1, H2 vs space; established 2026-12-18): EM1820 Npart ratio MP2/IMSRG(2), protons e8 -> e10: 16O 0.723 -> 0.724, 40Ca 0.827 -> 0.827, 48Ca 0.891 -> 0.888; max |dn| stays in the l0 j1/2 proton k1 orbit (40Ca 0.034, 48Ca 0.013); IMSRG(2) 16O hardness series moves <= 0.0034 in Npart e8 -> e10; GPU = CPU at e10 (OBDM 1e-15).

- F-Q1-005 (H3, space; established 2026-12-17): 16O EM1820 MP2/IMSRG(2) depletion ratio 0.723 (e8) -> 0.724 (e10); MP2 negatives (p1/2, p+n) 0 / 4 / 18 at e8 / e10 / e12, most negative -4.2e-5; IMSRG(2) e10 none.
- F-Q1-004 (H1, H2, H3; established 2026-12-17 at emax 8, hw 16; the trend with hardness is likely): MP2 negatives 5/11 (16O EM2020, EM2220, NNLOsat, DN2LOGO394; 40Ca NNLOsat), IMSRG(2) 0/11; depletion ratio MP2/IMSRG(2), protons: 16O 0.72/0.77/0.81/1.00/0.91, 40Ca 0.83/0.88/0.92/1.11/1.05 (EM1820/EM2020/EM2220/NNLOsat/DN2LOGO394); emax 8 only.

- F-Q1-002 (H3, established): 0 negative eigenvalues in 9 IMSRG(2) densities at e8 (16O/40Ca/48Ca B0, 16O B1/B2, 16O B0 for 4 more interactions); smallest 4.3e-8 (DN2LOGO394) to 2.3e-5 (48Ca).
- F-Q1-003 (IMSRG side of H2, established): monotonic rise of 16O hole depletion (p3/2 0.067 -> 0.099) and particle occupation (0.559 -> 0.837) along the hardness series; B1/B2 1.8% below B0 for EM1.8/2.0 (cause: basis or e_big, open).

- F-Q1-001 (G0 + T1-T3 at e6 + GPU = CPU; established, checked 2026-12-17): replicas agree to 9 decimals in energy and 2e-15 in the OBDM; T1 deviations ~3e-9.

Products: `products/Q1/ME_INVENTORY.md` final (2026-12-17, cycle 2). Densities under `products/Q1/densities/`: 33 at e_dens 8 (16O B0 at hw 12 and 20 for 4 interactions and at hw 12 and 14 for NNLOsat, cycle 9; 16O/40Ca/48Ca EM1820 B0+B2, 16O B1, 16O and 40Ca B0+B2 for 4 more interactions), 14 at e_dens 10 (40Ca EM2020, EM2220 B0 on GPU, cycle 11; 40Ca NNLOsat B0 on GPU, cycle 12; 40Ca DN2LOGO394 B0 on GPU, cycle 8; 16O/40Ca/48Ca EM1820 B0+B2; 16O B0 EM2020, EM2220, NNLOsat, DN2LOGO394 on GPU; cycles 6-7), 1 at e_dens 12 (16O EM1820 B0, cycle 12).

## Known so far (not a finding)


- MP2 densities come from D1's writer (build e0f6d48), in the HF basis of the full emax space.
- The subspace numbers pair MP2 (build e0f6d48) with IMSRG(2) densities from other builds. The HF orbits of both members agree in all 19 pairs, signs included (F-Q1-007), and a same-build repeat of all 11 densities at emax 8 gives the same matrix elements to 1.0e-14 (`data/b0e8sb_vs_b0e8.csv`).
- The `_OBDM.dat` file is written in the run's own basis (HF for basis=HF, NAT for basis=NAT) without basis coefficients (task Q1-2-C, `src/imsrg++.cc:1410-1423`); MP2-vs-IMSRG(2) comparisons are therefore made in the HF basis at equal emax.
