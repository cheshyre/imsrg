For EM1.8/2.0 no, for NNLOsat in 16O yes in energy and no in radius: in equal spaces the IMSRG(2) density leaves the energy truncation error at 8 -> 6 unchanged for EM1.8/2.0 (ratios 0.99 to 1.02 in 16O, 40Ca, 48Ca); for NNLOsat it cuts it in 16O by 40 to 56% in the pure form (B4 against B1) and by 25 to 42% in the hybrid form (B5 against B2) at e_small 6 and 8, but in 40Ca only by 9 to 11%, and frozen MP2 orbitals (B3) reach B5 within 5% or better; a 30% cut of the truncation error in both energy and charge radius is not seen in any case measured so far. Confidence: likely; e_big 12, the controls without splitting of Omega, and e_dens for B5 are queued.

Tables: data/ratios.md (all bases side by side: truncation T, steps S, offsets O, errors against B0; energy and radius), data/trunc.md, data/table_all.md, products/Q2/edens.md (e_dens).

## How to read the numbers

The error against the HF result (B0) holds two parts: the equal-space offset O(B) of IMSRG(2) (+0.1 to +0.4 MeV for EM1.8/2.0 at e 8, smaller for B4 and B5) and the truncation error T(B) inside the basis. Only T says whether the truncated space is better. The charter ratio is given too.

## Supporting findings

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

- Splitting of Omega: without it 16O EM1.8/2.0 B0 at e 8 is 0.319 MeV lower (-127.205519 against -126.886485 MeV, runs/Q2/ns10, runs/Q1/d8gpu), as in F-Q3-004. This is larger than the differences between the bases; whether it changes T is tested by ns10 (EM1.8/2.0) and ns10s (NNLOsat).
- 40Ca EM1.8/2.0 at 12 -> 10, error against B0 e 12 (B1, B2, B4, B5): 525, 466, 423, 353 keV and -0.0028, -0.0024, -0.0016, -0.0025 fm. The step 8 -> 10 shows no energy gain (B4/B1 1.01, B5/B2 1.01), so this is likely mostly the offset; at least 50 of the 173 keV between B1 and B5 are, if T(B5) >= 0 (runs/Q2/p12s, runs/Q4/same12). With it the table at e_small 6, 8, 10 is complete for 16O and 40Ca.
- 16O EM1.8/2.0, step 8 -> 10 at e_big 12: 46 (B1) to 24 keV (B4), 56 (B2) to 26 keV (B5). The one soft case with a shorter energy step; eq12 decides.
- e_dens for B4, EM1.8/2.0 (products/Q2/edens.md): against e_dens 12, e_dens 8 raises the energy of 16O by 0.17 (e_small 6) and 0.28 MeV (e_small 8), e_dens 10 by 0.004 and 0.021 MeV; 40Ca: 0.39 and 1.13 MeV at e_dens 8, 0.10 and 0.11 MeV at e_dens 10. B5 is queued (p14a).
- The control of the density file passes: B3 from the MP2 density file equals B3 at 8 -> 6 within 0.1 keV (runs/Q2/fr8).

## Inputs established in earlier cycles (not findings)

- The density read path works on Q1's e8 file: 190 entries read, 0 skipped, trace 16.0000000, EHF equal to the writer's (-90.2587934 MeV) (measured, Q2-1-B, runs/Q3/q3-l3p-s/n7-O16-B4x8-e6-t2-E6, runs/Q1/d8gpu/O16_EM1820_B0_ebig8_edens8). GPU- and CPU-written densities agree: 0 sign flips, largest difference 1e-15 (measured in cycle 3: runs/Q1/b0e8sb vs d8gpu and hard8gpu_O16, 16O, five interactions at e8; d10 vs hard10gpu, EM1.8/2.0 at e10).
- Large-space references reused from Q4: 16O EM1.8/2.0 e14 E = -127.201031 MeV, Rch = 2.57735 fm; 40Ca EM1.8/2.0 e12 E = -344.539291 MeV, Rch = 3.31058 fm (measured E, derived Rch; data/q4_reuse.csv, Q2-1-D).
