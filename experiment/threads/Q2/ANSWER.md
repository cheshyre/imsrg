For EM1.8/2.0 no useful gain, for NNLOsat in 16O yes in energy and no in radius: in equal spaces the IMSRG(2) density leaves the energy truncation error at e_small 6 unchanged for EM1.8/2.0 (ratios 0.99 to 1.02 in 16O, 40Ca, 48Ca) and lowers it at larger e_small by at most 34 keV (about half at e_small 8 in 16O, 20 to 26% at e_small 10 in 40Ca); for NNLOsat in 16O it cuts it by 40 to 56% in the pure form (B4 against B1) and 25 to 36% in the hybrid form (B5 against B2) at e_big 10, but frozen MP2 orbitals (B3) do about as well as B5; the charter's 30% cut in both energy and charge radius is not a useful pass in any case. Confidence: likely; the control without splitting of Omega is done for 16O and queued for 40Ca.

Tables: data/ratios.md (all bases side by side: truncation T, steps S, offsets O, errors against B0; energy and radius; column ns = 1 without splitting of Omega), data/trunc.md, data/table_all.md, products/Q2/edens.md (e_dens).

## How to read the numbers

The error against the HF result (B0) holds two parts: the equal-space offset O(B) of IMSRG(2) and the truncation error T(B) inside the basis. Only T says whether the truncated space is better. In 16O the offset of B2, B3, and B5 (B3: NNLOsat only) depends on the splitting of Omega and is at most 10 keV without it (F-Q2-010). The charter ratio is given too.

## Supporting findings

- F-Q2-010 (likely, checked, wording corrected): splitting of Omega, 16O at e_big 10. Without splitting the T ratios stay: EM1.8/2.0 at e_small 8 B4/B1 0.57, B5/B2 0.50; NNLOsat at 6 and 8 B4/B1 0.62, 0.50, B5/B2 0.68, 0.79. The offsets of B2, B3, B5 fall from 105 to 554 keV to at most 10 keV. The error against B0 at 10 -> 8 for EM1.8/2.0 is then 61 (B1), 45 (B4), 50 (B2), 26 keV (B5) (runs/Q2/ns10, ns10s).
- F-Q2-011 (likely, checked, wording corrected): T at e_big 10 and 12 for the soft and medium forces. 16O EM1.8/2.0 at 12 -> 8: B4/B1 0.48, B5/B2 0.46 (52 to 25 keV, 62 to 29 keV); 40Ca at 12 -> 8 1.00, 0.99, at 12 -> 10 0.80, 0.74 (122 to 98 keV, 134 to 100 keV). At 12 -> 10, 54 of the 58 keV that B5 gains on B1 in 16O and 150 of 173 keV in 40Ca are offset (runs/Q2/s10, s12im; runs/Q4/same12).
- F-Q2-012 (likely, checked, wording corrected): e_dens. At e_big 14, EM1.8/2.0, B5 from an e_dens 8 density lies 0.10 to 1.9 MeV above B2 (MP2 density in the full space). With e_dens 10 it is below B2 in 16O (8 to 40 keV), in calcium only at e_small 8, and these gains are about the size of the offset. For NNLOsat 16O e_dens 10 is too small at e_small 8 and 10 (runs/Q2/p14o, p14ca, p14c48, p14ho, p12n; runs/Q4/b45).
- F-Q2-009 (likely, checked, wording corrected): NNLOsat 16O at e_big 10, T in energy at e_small 6 and 8: B4/B1 0.60 and 0.44, B5/B2 0.64 and 0.75, BF/B3 0.94 and 0.85; T(8) is 249 (B1), 110 (B4), 281 (B2), 211 (B5), 181 (B3), 154 keV (BF). The radius of B4 is worse than that of B1. B1 and B2 differ by 1.3 MeV in the same space, ten times the gain at e_small 8 (runs/Q2/s10, p10h, p10f, fr10).
- F-Q2-007 (likely, checked, wording corrected): EM1.8/2.0, 8 -> 6: T(B4)/T(B1) and T(B5)/T(B2) in energy 0.99 to 1.02 in three nuclei. In radius the same pairs give 0.71 to 0.80 in 40Ca and 48Ca, and B5/B1 is 0.63 (40Ca) and 0.70 (48Ca); the step 8 -> 10 in 40Ca shows no radius gain from the density. In 16O the energy ratio falls with hardness: B4/B1 0.99, 0.97, 0.95, B5/B2 0.99, 0.96, 0.91 for EM1.8, EM2.0, EM2.2 (runs/Q2/s8im, p8b, fr8, p12s; runs/Q4/same8).
- F-Q2-006 (likely, checked, wording corrected): NNLOsat, 8 -> 6, energy: B4/B1 0.52, B5/B2 0.58 in 16O; 0.91 and 0.89 in 40Ca. BF/B3 0.95 and 0.96: with the HF occupied orbitals kept and only the particle block used, the density hardly matters. B3 does not reach B4 (T 1790 against 1286 keV in 16O). B4 does not improve the radius of B1 (runs/Q2/s8im, p8b, p8f, fr8, fr10).
- F-Q2-005 (likely, checked, wording corrected): 16O EM1.8/2.0, e_big 12: the B1 error at 12 -> 10 is 96% equal-space offset, so at least 52 of the 58 keV that B5 gains there are offset (if T(B5) >= 0); at 12 -> 8 at least 52 of 78 keV (runs/Q4/same12, runs/Q2/p12s).
- F-Q2-008 (established for 10 pairs, checked): B4 with e_small 6 and 8 and e_dens 10 is identical at e_big 10 and 14; expected for any e_small <= e_dens. Compare B4 with B1 at equal density space.
- F-Q2-001 (established, checked): T4 passes for 16O at emax 4: the IMSRG(2) density goes to the MP2 density in the perturbative limit (runs/Q2/t4).
- F-Q2-002 (established, checked): 40Ca and 48Ca EM1.8/2.0, e_big 10, e_small 6 and 8, error against B0 relative to B1: energy 0.91 to 1.005, radius 0.60 to 0.90 (runs/Q2/p10ca, runs/Q1/d10).
- F-Q2-003 (likely, checked): 16O EM1.8/2.0, e_big 12, error against B0 e 14, B5/B1 at e_small 6, 8, 10: energy 0.96, 0.64, 0.66, radius 0.28, 0.65, 0.79. The charter criterion is met at 12 -> 8 only; by F-Q2-005 at least two thirds of the energy gain there are offset (runs/Q2/p12s, p10o, p10f).
- F-Q2-004 (checked, wording corrected): 16O at 10 -> 8, B5/B1 against B0 in energy is 0.64 to 0.65 for EM1.8, EM2.0, EM2.2 (runs/Q2/p10h, p10f). In T a weak growth with hardness appears (F-Q2-007).

## Not findings yet (measured, unchecked)

- The control of the density file passes: B3 from the MP2 density file equals B3 at 8 -> 6 within 0.1 keV (runs/Q2/fr8).
- Open: 40Ca without splitting and 40Ca NNLOsat at 10 -> 10, 8, 6 (cx10, 63529005); 48Ca at 12 -> 10 (eb12b).

## Inputs established in earlier cycles (not findings)

- The density read path works on Q1's e8 file: 190 entries read, 0 skipped, trace 16.0000000, EHF equal to the writer's (-90.2587934 MeV) (measured, Q2-1-B, runs/Q3/q3-l3p-s/n7-O16-B4x8-e6-t2-E6, runs/Q1/d8gpu/O16_EM1820_B0_ebig8_edens8). GPU- and CPU-written densities agree: 0 sign flips, largest difference 1e-15 (measured in cycle 3: runs/Q1/b0e8sb vs d8gpu and hard8gpu_O16, 16O, five interactions at e8; d10 vs hard10gpu, EM1.8/2.0 at e10).
- Large-space references reused from Q4: 16O EM1.8/2.0 e14 E = -127.201031 MeV, Rch = 2.57735 fm; 40Ca EM1.8/2.0 e12 E = -344.539291 MeV, Rch = 3.31058 fm (measured E, derived Rch; data/q4_reuse.csv, Q2-1-D).
