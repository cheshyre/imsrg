Open: no B4/B5 energy or radius has been measured by Q2 yet; sets at e_big 8 and 10 (and B1/B2 at e_big 12) are still queued in cycle 5. The perturbative-limit test T4 passed, so gate G2 is met. Confidence: open.

## Supporting findings

- F-Q2-001 (established, checked): T4 passes for 16O at emax 4. The relative difference between the IMSRG(2) and MP2 densities (hh and pp blocks) falls from 0.49 at lambda = 1 to 0.017 at lambda = 1/16, by a factor 2.07 in the last halving (runs/Q2/t4).

## Inputs established in earlier cycles (not findings)

- The density read path works on Q1's e8 file: 190 entries read, 0 skipped, trace 16.0000000, EHF equal to the writer's (-90.2587934 MeV) (measured, Q2-1-B, runs/Q3/q3-l3p-s/n7-O16-B4x8-e6-t2-E6, runs/Q1/d8gpu/O16_EM1820_B0_ebig8_edens8). GPU- and CPU-written densities agree: 0 sign flips, largest difference 1e-15 (measured in cycle 3: runs/Q1/b0e8sb vs d8gpu and hard8gpu_O16, 16O, five interactions at e8; d10 vs hard10gpu, EM1.8/2.0 at e10).
- Large-space references reused from Q4: 16O EM1.8/2.0 e14 E = -127.201031 MeV, Rch = 2.57735 fm; 40Ca EM1.8/2.0 e12 E = -344.539291 MeV, Rch = 3.31058 fm (measured E, derived Rch; data/q4_reuse.csv, Q2-1-D).
