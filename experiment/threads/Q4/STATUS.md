Cycle 14, 2026-12-20T05:07Z, started (cycle 13 was cut off; the text below is from cycle 12).
On track, waiting for jobs: at e_small 10 the B2 - B1 gap of 16O NNLOsat stays at 1.48 MeV while B2 and B3 are 21 keV apart (F-Q4-014, numbers checked), so the basis choice for NNLOsat stays open; next milestone is same12h (the same gap at 12 -> 12).
**Gap queue** (40 jobs, pending, ids in PLAN.md "Run sets"): same12, same12h (equal spaces at emax 12), nat12, ref14h, ref14c (es 12 and references), hwhardr, hwhard10 (16O hw spread, hard), ca40hr, ca40h, ca40hr14 (40Ca, hard), hard12, eb16h (es 12, e_big 16, hard), ca48b3 (B3 in 48Ca), and new b45 (B4/B5 pure, hybrid, frozen at e_big 14, 63457919 to 63457936).
**Read first after the gap:** (1) same12 and same12h: B2-B1 and B3-B2 at 12 -> 12; (2) ref14h: NNLOsat reference; (3) D1's gates 63454394 and 63426646, then b45; (4) PLAN.md "Next cycles".
Cycle 12, 2026-12-19T00:07Z, closed; numbers of F-Q4-014 and F-Q4-015 checked, wording corrected. Verdicts: H1 to H5 for EM1.8/2.0; hard: H2, part of H5; H1 and H3 open for NNLOsat.
- Done: hard10 (12 of 12 converged; the stack setting works, three repeats identical), h5sgn (signed ordering does not repair B2 for NNLOsat, F-Q4-015).
- **For Q2 and the director:** b45 runs B4/B5 at e_big 14 from Q1's e_dens 10 densities, es 6/8: 16O and 40Ca (NNLOsat, EM1.8/2.0), 16O DN2LOGO394, 48Ca EM1.8/2.0. Q2 need not repeat these.
- Node-hours: cpu 238.4 of 500 including queued jobs (nat.py), gpu 0 of 1500. No more needed.
