MP2 natural orbitals capture nearly the same occupation as IMSRG(2) ones for EM1.8/2.0 and are much worse for NNLOsat at small e_small: at e_small 6 and emax 10 the MP2 subspace misses 1.3e-4 (16O) and 2.0e-3 (40Ca) particles of IMSRG(2) occupation for EM1.8/2.0, but 1.0e-2 and 4.8e-2 for NNLOsat, falling to 1.0e-3 and 9.6e-3 at e_small 8; in 16O at e_small 10 (emax 12) at most 1.9e-4 is lost for all five interactions. The loss is in the MP2 orbitals, mostly not in their order. Confidence: established at hw 16 with IMSRG(2) as the reference (F-Q1-004 to F-Q1-008, F-Q1-010, F-Q1-011, F-Q1-013, all checked); open at e_small 10 for 40Ca with the hard interactions (four runs in progress).

**Correction, cycle 12:** answers of cycles 8 to 11 said that the code drops orbits with negative MP2 occupation first and that the NNLOsat loss stays at 2.5e-2 at e_small 8. This is withdrawn: the code orders by absolute occupation (`src/HFMBPT.cc`, `GetNaturalOrbitals`). No new ordering option is needed.

Scope: HF basis, emax 8 and 10 (emax 12 for 16O and 40Ca EM1.8/2.0 and for 16O with all five interactions), hw 16 (16O at emax 8 also at hw 12 and 20, NNLOsat at hw 12 and 14). The loss is the IMSRG(2) occupation that the MP2-selected orbits miss, compared with the best subspace of the same size. It takes IMSRG(2) as the reference: for the hard interactions an error of IMSRG(2) itself is not excluded. e_small 10 is measured at emax 12 only: EM1.8/2.0 3.5e-5 (16O) and 1.7e-4 (40Ca); 16O EM2.0/2.0 7.7e-5, EM2.2/2.0 1.2e-4, DN2LOGO394 8.6e-5, NNLOsat 1.9e-4 (F-Q1-013). These are 1.8 to 2.7 times the occupation that the best subspace of that size discards.

How the difference scales:

- **Nucleus:** for EM1.8/2.0 MP2 gives too few particles above the Fermi level; the proton ratio MP2/IMSRG(2) is 0.72 in 16O, 0.83 in 40Ca, and 0.89 in 48Ca, and changes by at most 0.003 from emax 8 to 10.
- **Hardness:** in 16O the ratio rises from 0.72 (EM1.8/2.0) to 1.00 (NNLOsat) at emax 8, so the total depletion looks best where the subspace is worst. For NNLOsat it falls with the space, 0.997, 0.980, 0.968 at emax 8, 10, 12.
- **Space:** the loss at e_small 6 grows from emax 8 to 10 by 1.06 (NNLOsat) to 1.9 times in 16O, and by 1.0 (EM1.8/2.0) to 1.9 times (NNLOsat) in 40Ca; the loss of plain HF orbitals grows by 1.5 to 2.0 times. For EM1.8/2.0 the depletion ratio is unchanged up to emax 12 (16O 0.724, 40Ca 0.827), and the 40Ca loss at e_small 6 stays at 2.0e-3 (at e_small 8 it still rises, 2.1e-4 to 3.0e-4 from emax 10 to 12). For 16O NNLOsat at e_small 6 the loss goes from 1.0e-2 to 1.5e-2 from emax 10 to 12 in the code's order, but only to 1.1e-2 with the best choice of the same orbits.
- **Frequency:** in 16O at emax 8 the summed IMSRG(2) particle occupation changes by at most 1.3% between hw 12 and 20 (NNLOsat: 0.2% between hw 12 and 16); single orbits change more, up to 6% (F-Q1-009). The MP2 loss rises from EM1.8/2.0 to EM2.2/2.0 at hw 12, 16, and 20; at e_small 6 the NNLOsat loss is 71 times (hw 12) and 87 times (hw 16) the EM1.8/2.0 one, and 83 to 91% of it sits in the p1/2 blocks. DN2LOGO394 does not fit a single hardness order: it loses less than its occupation suggests (F-Q1-009).
- **Negative occupations:** MP2 has them in 5 of 11 cases at emax 8, and in all 8 hard-interaction cases and 16O EM1.8/2.0 at emax 10 (down to -1.1e-2, 16O NNLOsat); in 16O EM1.8/2.0 they keep growing to emax 12 (18 of them, down to -4.2e-5). They also grow from emax 10 to 12 for NNLOsat, to -1.5e-2 (16O) and -1.8e-2 (40Ca) (F-Q1-011). The lowest value also grows in size from emax 10 to 12 for EM2.0/2.0, EM2.2/2.0, and DN2LOGO394 in 16O and 40Ca (at most 1.1e-3 in size; rows added in cycle 15, not checked by a second agent). No IMSRG(2) density checked has any.
- **Ordering:** the code's order by absolute occupation is the best choice among the MP2 orbits in all 16O cases at emax 8 and 10, and close to it in 40Ca (NNLOsat at emax 10, e_small 6: 4.8e-2 against 4.2e-2). A signed order would be up to 25 times worse (16O NNLOsat, emax 10, e_small 8). At emax 12 and e_small 8 in 16O EM1.8/2.0 it is 16% above the best choice. For 16O NNLOsat at emax 12 it is 1.7 times (e_small 4) and 1.4 times (e_small 6) the best choice, because orbits with negative occupation (p1/2 p, p3/2 p) displace positive ones of nearly the same size (F-Q1-013).
- **Angles (code's order, F-Q1-012):** at emax 8 and 10 and e_small 6 the largest principal angle is 5 to 10 deg for EM1.8/2.0 and 51 to 63 deg for NNLOsat, in p1/2 (16O) and in s1/2 and d3/2 (40Ca). For EM1.8/2.0 angles above 30 deg (up to 89) appear only in 16O at e_small 8 and 10 and in 40Ca at e_small 10, in blocks that each lose less than 1e-4 particles. Part of the largest angles comes from the order of the MP2 orbits; the p1/2 angles of 16O NNLOsat do not. Judge a truncation by the loss, not by the angle.
- **Against plain HF orbitals:** MP2 orbitals lose less in every case measured.

## Supporting findings

- F-Q1-013 (H2, H4, space; established, text corrected after the check): 16O at emax 12 for five interactions, e_small 4 to 10, and where the ordering costs.
- F-Q1-012 (angles; likely; numbers checked, text corrected after the check): largest principal angle for 24 pairs at e_small 4 to 10, in the code's order.
- F-Q1-011 (H3, H4, space; established): 40Ca EM1.8/2.0 at emax 12, e_small 4 to 10; negative MP2 occupations at emax 8, 10, 12 in five cases.
- F-Q1-010 (H3, H4, space; established): 16O EM1.8/2.0 at emax 12, e_small 4 to 10.
- F-Q1-009 (H2, both sides; likely; numbers checked, text corrected after the check): occupations, MP2 loss, and ratio in 16O at emax 8 for five interactions at three frequencies each.
- F-Q1-008 (H4, H2, space; established): loss at emax 10 for 11 pairs, e_small 4, 6, 8, with signed and absolute ordering; growth of the negative MP2 occupations from emax 8 to 10.
- F-Q1-007 (H4, H2; established, text corrected in cycle 12): loss and angles at emax 8 for 11 pairs and at emax 10 for EM1.8/2.0. Most of the NNLOsat error at emax 8 comes from the particle-hole part of the MP2 density.

- F-Q1-006 (H1, H2 vs space; established 2026-12-18): EM1820 Npart ratio MP2/IMSRG(2), protons e8 -> e10: 16O 0.723 -> 0.724, 40Ca 0.827 -> 0.827, 48Ca 0.891 -> 0.888; max |dn| stays in the l0 j1/2 proton k1 orbit (40Ca 0.034, 48Ca 0.013); IMSRG(2) 16O hardness series moves <= 0.0034 in Npart e8 -> e10; GPU = CPU at e10 (OBDM 1e-15).

- F-Q1-005 (H3, space; established 2026-12-17): 16O EM1820 MP2/IMSRG(2) depletion ratio 0.723 (e8) -> 0.724 (e10); MP2 negatives (p1/2, p+n) 0 / 4 / 18 at e8 / e10 / e12, most negative -4.2e-5; IMSRG(2) e10 none.
- F-Q1-004 (H1, H2, H3; established 2026-12-17 at emax 8, hw 16; the trend with hardness is likely): MP2 negatives 5/11 (16O EM2020, EM2220, NNLOsat, DN2LOGO394; 40Ca NNLOsat), IMSRG(2) 0/11; depletion ratio MP2/IMSRG(2), protons: 16O 0.72/0.77/0.81/1.00/0.91, 40Ca 0.83/0.88/0.92/1.11/1.05 (EM1820/EM2020/EM2220/NNLOsat/DN2LOGO394); emax 8 only.

- F-Q1-002 (H3, established): 0 negative eigenvalues in 9 IMSRG(2) densities at e8 (16O/40Ca/48Ca B0, 16O B1/B2, 16O B0 for 4 more interactions); smallest 4.3e-8 (DN2LOGO394) to 2.3e-5 (48Ca).
- F-Q1-003 (IMSRG side of H2, established): monotonic rise of 16O hole depletion (p3/2 0.067 -> 0.099) and particle occupation (0.559 -> 0.837) along the hardness series; B1/B2 1.8% below B0 for EM1.8/2.0 (cause: basis or e_big, open).

- F-Q1-001 (G0 + T1-T3 at e6 + GPU = CPU; established, checked 2026-12-17): replicas agree to 9 decimals in energy and 2e-15 in the OBDM; T1 deviations ~3e-9.

Products: `products/Q1/ME_INVENTORY.md` final (2026-12-17, cycle 2). Densities under `products/Q1/densities/`: 33 at e_dens 8 (16O B0 at hw 12 and 20 for 4 interactions and at hw 12 and 14 for NNLOsat, cycle 9; 16O/40Ca/48Ca EM1820 B0+B2, 16O B1, 16O and 40Ca B0+B2 for 4 more interactions), 14 at e_dens 10 (40Ca EM2020, EM2220 B0 on GPU, cycle 11; 40Ca NNLOsat B0 on GPU, cycle 12; 40Ca DN2LOGO394 B0 on GPU, cycle 8; 16O/40Ca/48Ca EM1820 B0+B2; 16O B0 EM2020, EM2220, NNLOsat, DN2LOGO394 on GPU; cycles 6-7), 6 at e_dens 12 (16O NNLOsat B0, cycle 19; 16O EM1820 B0, cycle 12; 40Ca EM1820 B0, cycle 13; 16O EM2020, EM2220, DN2LOGO394 B0, cycle 17).

## Known so far (not a finding)


- MP2 densities come from D1's writer (build e0f6d48), in the HF basis of the full emax space.
- The subspace numbers pair MP2 (build e0f6d48) with IMSRG(2) densities from other builds. The HF orbits of both members agree in the 23 pairs compared up to cycle 12, signs included (F-Q1-007), and a same-build repeat of all 11 densities at emax 8 gives the same matrix elements to 1.0e-14 (`data/b0e8sb_vs_b0e8.csv`).
- The `_OBDM.dat` file is written in the run's own basis (HF for basis=HF, NAT for basis=NAT) without basis coefficients (task Q1-2-C, `src/imsrg++.cc:1410-1423`); MP2-vs-IMSRG(2) comparisons are therefore made in the HF basis at equal emax.
