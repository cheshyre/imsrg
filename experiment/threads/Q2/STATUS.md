Cycle 15, 2026-12-20T11:07Z: started.
For EM1.8/2.0 the IMSRG(2) density lowers the energy truncation error by at most 34 keV, for NNLOsat 16O by 25 to 56%; the gain in 16O survives without splitting of Omega (F-Q2-010 to 012, all checked, numbers confirmed, wording corrected).
Cycle 14, 2026-12-20, closed. On track, waiting for jobs.
- Done: eq12, eq10b, p14a, ns10s read, all flows converged. Splitting explains the offset of B2, B3, B5 against B0 in 16O, not the gain in T.
- For Q5: an IMSRG(2) density from e_dens 8 does worse than the full-space MP2 density for EM1.8/2.0 and 16O NNLOsat (F-Q2-012); products/Q2/edens.md has B4 and B5.
- Running: eb12b 63517721 (40Ca NNLOsat and 48Ca at e_big 12), p14b 63517722. Submitted: cx10 63529005 (40Ca without splitting, 40Ca NNLOsat at e_big 10; 6.5 h limit).
- Read first next cycle: PLAN.md "Next cycles", item 1.
- Needs: 16O NNLOsat density at e_dens 12 from Q1 (not published; its CPU jobs are queued or running).
- Done criteria: the table for 16O and 40Ca at e_small 6, 8, 10 is complete; the verdict is likely, final after cx10 (target hour 90).
- Node-hours: cpu 34 of 400 at the start of this cycle (driver), cx10 books up to 6.5 more; gpu 7 of 2500.
