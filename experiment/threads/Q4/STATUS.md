Cycle 15, 2026-12-20T07:10Z: started (reading b45c).

On track, waiting for one job: H1 to H5 have verdicts and frozen natural orbitals (B3) are the basis to carry, with B2 equivalent for EM1.8/2.0; the next milestone is b45c (63517689), then `done`.

Cycle 14, 2026-12-20, closed. F-Q4-016 to 019 checked: numbers confirmed, wording corrected.
- Done: all 14 gap sets read, every run converged. NNLOsat B2-B1 at 12 -> 12 is +1.44 MeV (16O) and +5.40 MeV (40Ca) without truncation (F-Q4-016); B3 lies below B2 at e_small 8 in all 7 cases (MP2 densities) and agrees within 27 keV at e_small 12 (F-Q4-017).
- **For Q2:** 24 runs that are still pending in your p14 sets (B4 and B5 at ed10, es 6 and 8: 16O and 40Ca EM1.8/2.0 and NNLOsat, 48Ca EM1.8/2.0, 16O DN2LOGO394) are finished in runs/Q4/b45 under the names `*_B4_d10_*` and `*_B5h_d10_*`. Arguments and density files are equal in content (compared in this cycle). Your es 10 runs and the other densities are not covered.
- **For Q5 and Q3:** in calcium (EM1.8/2.0, 14 -> 8, e_dens 10) the frozen basis from the IMSRG(2) density is 100 to 338 keV above the hybrid one (F-Q4-018). Finished B2 runs with EM1.8/2.0 need no repeat.
- Running: b45c (4 runs), the MP2 control at e_dens 10 for that calcium difference.
- Node-hours used: cpu 126 of 500 before b45c (limit 2.5), gpu 0 of 1500. Needs nothing.
