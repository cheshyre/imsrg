Likely not for soft interactions, open for NNLOsat: for 16O EM1.8/2.0 the lower energy error of the IMSRG(2)-density bases (B5 against B1: 34 to 36% at e_big 12, e_small 8 and 10) is mostly a same-space offset of IMSRG(2) and not a better truncated space, 40Ca and 48Ca show less than 10% for EM1.8/2.0, while for NNLOsat in 16O the IMSRG(2) density shortens the energy step from e_small 6 to 8 by 36 to 39%; the 30% criterion in both energy and charge radius is met in 1 of 5 cases for 16O EM1.8/2.0 and in none for calcium or NNLOsat. Confidence: calcium EM1.8/2.0 at e_big 10 established, 16O likely; the offsets of B4 and B5 are queued.

Table so far: data/table_all.md (all errors and ratios, two references). Offsets and truncation errors per basis: data/trunc.md. Missing: B4/B5 at e_small 10 for 40Ca, and the equal-space runs of B4/B5; all queued.

## Supporting findings

- F-Q2-001 (established, checked): T4 passes for 16O at emax 4. The relative difference between the IMSRG(2) and MP2 densities (hh and pp blocks) falls from 0.49 at lambda = 1 to 0.017 at lambda = 1/16, by a factor 2.07 in the last halving (runs/Q2/t4).

- F-Q2-002 (established, checked): 40Ca and 48Ca, EM1.8/2.0, e_big 10, e_small 6 and 8. Error against B0 at e 10, relative to B1: energy 0.91 to 1.005, radius 0.60 to 0.90. At e_small 8, B5 gains only 4% in radius over B2. A cancellation in the radius is not excluded (runs/Q2/p10ca, runs/Q1/d10).
- F-Q2-003 (likely, checked): 16O EM1.8/2.0, error against B0 at e 14, B5/B1: energy 0.96, 0.64, 0.66 and radius 0.28, 0.65, 0.79 at e_big 12, e_small 6, 8, 10. The criterion is met only at 12 -> 8. Of the 78 keV gain at e_small 8, 58 keV remain at e_small 10, so a basis offset is the main open alternative (runs/Q2/p12s, p10o, p10f).

- F-Q2-004 (likely against B0, open as truncation; checked, wording corrected): 16O at e_big 10, e_small 8, B5/B1 in energy is 0.65, 0.64, 0.64 for EM1.8, EM2.0, EM2.2, so the relative gain does not grow with hardness; the radius ratio falls (0.73, 0.49, 0.37), but not through the density alone (runs/Q2/p10h, p10f).

- F-Q2-005 (@5@): 16O EM1.8/2.0, e_big 12. B1 in the full e 12 space already lies 160.6 keV above B0, and its error at 12 -> 10 is 166.8 keV. B5 at 12 -> 10 lies 52 keV below the untruncated B1. If truncation raises the energy, it explains at most 6 of the 58 keV gain at e_small 10 and at most 26 of the 78 keV at e_small 8 (runs/Q4/same12, runs/Q2/p12s).
- F-Q2-006 (@6@): NNLOsat in 16O: step 6 -> 8 at e_big 10 B4/B1 = 0.61, B5/B2 = 0.64; error at 8 -> 6 B4/B1 = 0.39 to 0.50 and B5/B2 = 0.58 to 0.62 at hw 12, 14, 16. B4 improves the energy and not the radius of B1, B5 the radius and not the energy. DN2LOGO394: step ratios 0.93 to 1.02 (runs/Q2/p8f, p10f).

- Not a finding yet (derived, unchecked), each basis against itself (data/steps.md): for EM1.8/2.0 the energy step from e_small 6 to 8 is as large for B4/B5 as for B1/B2 (B4/B1 and B5/B2 1.01 to 1.06, in 16O, 40Ca, 48Ca at e_big 10 and in 16O at e_big 12). Only the step from 8 to 10 in 16O is smaller (B4/B1 0.51, B5/B2 0.47, e_big 12); calcium has no such step with B4/B5 yet. The answer depends on e_small and on the nucleus.

- Radius ratios mean nothing where an error crosses zero: B2 for EM2.2/2.0 and DN2LOGO394 in 16O at 10 -> 6 (errors +0.0008 and +0.0010 fm). Use the differences in fm in data/table_all.md there.

- Not a finding yet (measured, unchecked), 8 -> 6, B4/B1 in energy against B0 at e 8: 16O EM1.8/2.0 0.91, 16O EM2.0/2.0 0.92, 40Ca NNLOsat 0.91, 40Ca with the other four interactions 0.99 to 1.01. This confirms the director's quick read (runs/Q2/p8b).

## Inputs established in earlier cycles (not findings)

- The density read path works on Q1's e8 file: 190 entries read, 0 skipped, trace 16.0000000, EHF equal to the writer's (-90.2587934 MeV) (measured, Q2-1-B, runs/Q3/q3-l3p-s/n7-O16-B4x8-e6-t2-E6, runs/Q1/d8gpu/O16_EM1820_B0_ebig8_edens8). GPU- and CPU-written densities agree: 0 sign flips, largest difference 1e-15 (measured in cycle 3: runs/Q1/b0e8sb vs d8gpu and hard8gpu_O16, 16O, five interactions at e8; d10 vs hard10gpu, EM1.8/2.0 at e10).
- Large-space references reused from Q4: 16O EM1.8/2.0 e14 E = -127.201031 MeV, Rch = 2.57735 fm; 40Ca EM1.8/2.0 e12 E = -344.539291 MeV, Rch = 3.31058 fm (measured E, derived Rch; data/q4_reuse.csv, Q2-1-D).
