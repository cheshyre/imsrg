Mostly no: the IMSRG(2) density lowers the truncation error in energy clearly only for NNLOsat (at e_small 6 and 8 by 38 to 56% pure and 21 to 40% hybrid in 16O at e_big 10 and 12, by 13 to 27% in 40Ca at e_big 10), gives no useful gain in energy for EM1.8/2.0, and the charter's 30% cut in both energy and charge radius is met only formally, by B5 in 16O at e_small 8 and 10, never in calcium and never at e_small 6 (confidence: likely; open: 40Ca NNLOsat at e_big 12 with e_dens 12).

**The charter criterion (error against B0, B4 or B5 against B1, both ratios at most 0.70).** Met by B5 only, in 16O only (energy, radius ratio):

| Case | Reference | Energy | Radius |
|---|---|---|---|
| EM1.8/2.0, 12 -> 8 | e 14 (e 12) | 0.64 (0.63) | 0.65 (0.61) |
| EM1.8/2.0, 14 -> 8 and 14 -> 10, e_dens 12 | e 14 | 0.65, 0.67 | 0.55, 0.69 |
| EM2.0/2.0, EM2.2/2.0, 10 -> 8 | e 10; energy fails against e 12 (0.75, 0.81) | 0.64, 0.64 | 0.49, 0.37 |
| DN2LOGO394, 14 -> 8, e_dens 10 | e 14 | 0.699 | 0.33 |
| NNLOsat, 10 -> 8, without splitting of Omega | e 10 | 0.18 | 0.32 |
| NNLOsat, 12 -> 10, e_dens 12 | e 12; energy fails against e 14 (0.82) | 0.61 | 0.30 |

Where the equal-space offset is measured, most of the energy gain in these cases is offset, not truncation: 54 of 78 keV (EM1.8/2.0, 12 -> 8), 106 of 126 keV (EM2.0/2.0), 187 of 208 keV (EM2.2/2.0). For NNLOsat at 10 -> 8 it is the offset of B1 (-1638 keV); at 12 -> 10 the errors of B5 and B1 have opposite signs and are almost all offset (484 of 528, -902 of -863 keV), and B2 passes as well (0.67, 0.41), so the density is not the cause. At e_big 14 the offset is not measured. In 40Ca at 12 -> 10 the energy passes (0.67; 0.55 without splitting), the radius fails (0.88, 1.06).

**Truncation error T in energy, at equal e_big and orbital form (B4/B1 pure, B5/B2 hybrid):**

- EM1.8/2.0: changes by at most 2% at e_small 6 (16O, 40Ca, 48Ca) and in calcium at e_small 8. It falls by 43 to 54% in 16O at e_small 8 (at most 34 keV), by 19 to 26% in 40Ca at 12 -> 10 (24 to 37 keV, with and without splitting), and by 5 to 8% in 48Ca at 12 -> 10 (10 to 18 keV, split only).
- Medium forces at e_small 8, e_big 10: falls by 28 to 42% in 16O (EM2.0/2.0, EM2.2/2.0, DN2LOGO394; 19 to 60 keV) and by 15 to 19% in 40Ca with DN2LOGO394 (0.31 to 0.39 MeV).
- NNLOsat, e_small 6 and 8: the ranges of the first sentence (e_big 10 with and without splitting; 16O at e_big 12 with e_dens 12 split only: B4/B1 0.52, 0.48, B5/B2 0.60, 0.79; F-Q2-018). At 12 -> 10 T is at most 43 keV in 16O and the comparison is not resolved. Frozen MP2 orbitals (B3) give 68% or more of the gain of B5 over B2, but do not reach B4 (16O, 10 -> 8: 181 against 110 keV).
- A density space that is too small costs the gain: for NNLOsat at e_big 12 with e_dens 10 B5/B2 is 2.1 and 15 in 16O at e_small 8 and 10 (0.79 and 1.08 with e_dens 12) and 3.5 in 40Ca at 10 (still 0.89 at 8). At e_small 6 e_dens 10 is enough (0.64 and 0.88).

**Truncation error in charge radius:** improves at e_small 6 only: in calcium for EM1.8/2.0 (20 to 35%), and for NNLOsat in the hybrid form (B5/B2 0.51 in 16O, 0.40 in 40Ca at e_big 10, split; 0.72 in 16O at e_big 12); the pure form (B4) makes it worse for NNLOsat at e_big 10 (16O at 12 -> 6: 0.84 in size, opposite sign). At e_small 8 there is no gain in calcium or for NNLOsat; the 16O terms for EM1.8/2.0 are below 0.0005 fm and carry no information.

**Open:** 40Ca NNLOsat at e_big 12 with e_dens 12 (d12ca, waits for Q1's density); NNLOsat at e_big 12 without splitting; 48Ca at 12 -> 10 without splitting; densities from flows without splitting.

This text was checked as a whole against the raw outputs in cycle 19 (all rows of data/final_table.md recomputed, largest deviation 0.05 keV). The check did not confirm the earlier first paragraph; its corrections are applied, not rechecked. The rows for 16O NNLOsat at e_big 12 with e_dens 12 were added in cycle 22 from F-Q2-018.

Tables: data/final_table.md (one row per case: T of B1, B4, B2, B5, B3, BF at e_small 6, 8, 10 and scheme), data/ratios.md (all bases side by side: truncation T, steps S, offsets O, errors against B0; energy and radius; column ns = 1 without splitting of Omega), data/trunc.md, data/table_all.md, products/Q2/edens.md (e_dens).

## How to read the numbers

The error against the HF result (B0) holds two parts: the equal-space offset O(B) of IMSRG(2) and the truncation error T(B) inside the basis. Only T says whether the truncated space is better. At e_big 10 the offset of B2, B3, and B5 depends on the splitting of Omega and is at most 10 keV without it (16O: F-Q2-010, B3 for NNLOsat only; 40Ca, 48Ca with EM1.8/2.0, B2 and B5: F-Q2-015); in 40Ca with NNLOsat it is 10 to 16 keV (F-Q2-017). The charter ratio is given too.

## Supporting findings

- F-Q2-018 (likely, numbers checked, wording corrected): 16O NNLOsat at e_big 12 with e_dens 12, T in energy at e_small 6, 8, 10: B4/B1 0.52, 0.48, 0.27, B5/B2 0.60, 0.79, 1.08, BF/B3 0.94, 0.85, 0.40. T(8) is 367 (B1), 175 (B4), 401 (B2), 319 (B5), 277 (B3), 237 keV (BF); T(10) is 10 to 43 keV and not resolved. B5 with e_dens 12 lies 239, 527, 573 keV below B5 with e_dens 10 (runs/Q2/p12n, s12im; runs/Q4/same12h).
- F-Q2-017 (likely, numbers checked, wording corrected): without splitting of Omega in the final flow (densities from split B0 flows) the 40Ca T ratios stay within 0.03 of the split ones: EM1.8/2.0 at e_big 12, e_small 10 B4/B1 0.81, B5/B2 0.75 (at 8: 0.99, 0.98); NNLOsat at e_big 10, e_small 6, 8 B5/B2 0.87, 0.80, BF/B3 0.97, 0.91; DN2LOGO394 at 8 B4/B1 0.85, B5/B2 0.83. Offsets of B2, B5 3 keV (EM1.8/2.0), 10 to 16 keV (NNLOsat); B1 keeps 71 keV (runs/Q2/ns12, ns10s).
- F-Q2-016 (likely, numbers checked, wording corrected): 40Ca NNLOsat at e_big 10, T in energy at e_small 6 and 8: B4/B1 0.85 and 0.73, B5/B2 0.86 and 0.77, BF/B3 0.96 and 0.89; B4/B1 without splitting 0.86 and 0.75. T(8) is 8.1 (B1), 5.9 (B4), 8.7 (B2), 6.6 (B5), 7.3 (B3), 6.5 MeV (BF). The radius does not improve at e_small 8 (runs/Q2/s10, p10n, fr10, ns10s).
- F-Q2-015 (likely, checked, wording corrected): 40Ca and 48Ca EM1.8/2.0 at e_big 10 without splitting of Omega: T ratios at e_small 6 and 8 stay at 0.99 to 1.01. Offsets of B2 and B5 fall to 3-4 keV. Error against B0, B5/B1 at e_small 6, 8: energy 1.01, 0.95 (40Ca), 1.00, 0.97 (48Ca); radius 0.60, 0.87 and 0.70, 0.91 (runs/Q2/ns10).
- F-Q2-013 (likely, checked): 48Ca EM1.8/2.0 at e_big 12, error against B0, e_small 6, 8, 10: B4/B1 1.00, 0.97, 0.84, B5/B1 1.01, 0.96, 0.77 in energy; 0.78, 0.90, 0.78 and 0.69, 0.90, 0.90 in radius. The criterion is not met. In T at e_small 6, 8, 10: B4/B1 1.01, 1.00, 0.95, B5/B2 1.01, 0.99, 0.92; at e_small 10 90% of the gain of B4 on B1 is offset (split scheme) (runs/Q2/p12s, runs/Q4/h4, ref12).
- F-Q2-014 (likely, numbers checked, consequence corrected): 40Ca at e_big 14 with e_dens 10: B5 is below B2 at e_small 6 and 8, above it at 10 (NNLOsat 3.4 MeV, DN2LOGO394 0.09 MeV; at e_big 12 NNLOsat 3.0 MeV, this row unchecked). For NNLOsat B5 is above frozen MP2 orbitals (B3) from e_small 8 on; in the same density space it is below them at 6 and 8 (runs/Q2/p14hca, p12n; runs/Q4/b45, ca40h).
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
- F-Q2-003 (likely, checked): 16O EM1.8/2.0, e_big 12, error against B0 e 14, B5/B1 at e_small 6, 8, 10: energy 0.96, 0.64, 0.66, radius 0.28, 0.65, 0.79. Within these five cases (e_big 10 and 12) the charter criterion is met at 12 -> 8 only; by F-Q2-005 at least two thirds of the energy gain there are offset (runs/Q2/p12s, p10o, p10f).
- F-Q2-004 (checked, wording corrected): 16O at 10 -> 8, B5/B1 against B0 in energy is 0.64 to 0.65 for EM1.8, EM2.0, EM2.2; with the radius (0.49, 0.37) the criterion is met for EM2.0 and EM2.2 against B0 at e 10 (runs/Q2/p10h, p10f). In T a weak growth with hardness appears (F-Q2-007).

## Not findings yet (measured, unchecked)

- The control of the density file passes: B3 from the MP2 density file equals B3 at 8 -> 6 within 0.1 keV (runs/Q2/fr8).
- Open: 40Ca NNLOsat at e_big 12 with e_dens 12 (d12ca, 63537296).

## Inputs established in earlier cycles (not findings)

- The density read path works on Q1's e8 file: 190 entries read, 0 skipped, trace 16.0000000, EHF equal to the writer's (-90.2587934 MeV) (measured, Q2-1-B, runs/Q3/q3-l3p-s/n7-O16-B4x8-e6-t2-E6, runs/Q1/d8gpu/O16_EM1820_B0_ebig8_edens8). GPU- and CPU-written densities agree: 0 sign flips, largest difference 1e-15 (measured in cycle 3: runs/Q1/b0e8sb vs d8gpu and hard8gpu_O16, 16O, five interactions at e8; d10 vs hard10gpu, EM1.8/2.0 at e10).
- Large-space references reused from Q4: 16O EM1.8/2.0 e14 E = -127.201031 MeV, Rch = 2.57735 fm; 40Ca EM1.8/2.0 e12 E = -344.539291 MeV, Rch = 3.31058 fm (measured E, derived Rch; data/q4_reuse.csv, Q2-1-D).
