Cycle 13, 2026-12-20T06:07Z, started.
For EM1.8/2.0 the IMSRG(2) density gives no better truncated space in energy (T ratios 0.99 to 1.02 at 8 -> 6); for NNLOsat in 16O it halves the truncation error, but frozen MP2 orbitals come within 2% of the hybrid form (B5).
Cycle 12, 2026-12-20T05:07Z, closed. F-Q2-005 to 008 checked: all numbers confirmed, wording of 005, 006, 007 corrected.
- Done: s8im, fr8, fr10, p12s 40Ca read; 14 stuck shared jobs replaced by 5 full-node jobs; runs that Q4 (b45) or we already have are left out.
- Queue: eq12 63517664 (12 -> 12), eq10b 63517719 (10 -> 10, Magnus control, NNLOsat first), p14a 63517720 (e_dens for B5), eb12b 63517721 (NNLOsat 12 -> 6, 8, 10; 48Ca), p14b 63517722.
- Read first next cycle: PLAN.md "Next cycles".
- For Q5: products/Q2/edens.md has the e_dens series of B4 (a B4 basis does not depend on e_big > e_dens, F-Q2-008); B5 follows with p14a.
- Needs: 16O NNLOsat density at e_dens 12 from Q1 (hard12cpu).
- Done criteria: the table for 16O and 40Ca at e_small 6, 8, 10 is complete; the verdict is likely, not final.
- Node-hours: cpu 63 used, 32 reserved, of 400; gpu 7 of 2500.
