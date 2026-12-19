Cycle 12, 2026-12-19T00:07Z: started.
On track, waiting for jobs: in equal spaces without truncation (8 -> 8) B2 and B3 agree within 30 keV, while B1 and B2 differ by 1.05 MeV (16O) and 3.9 MeV (40Ca) for NNLOsat (F-Q4-013), so the basis choice for NNLOsat stays open; next milestone is the first run at e_small >= 10 with the stack setting.
**Gap queue** (33 jobs, none started, limits sum to 168.5 node-hours, ids in PLAN.md "Run sets"): h5sgn (signed ordering), hard10, same12, same12h (new, 63431278: does the NNLOsat offset persist at 12 -> 12), nat12, ref14h, ref14c (es >= 10 and references), hwhardr, hwhard10 (16O hw spread, hard), ca40hr, ca40h, ca40hr14 (40Ca, hard), hard12, eb16h (es 12, e_big 16, hard), ca48b3 (B3 in 48Ca).
**Read first after the gap:** (1) hard10: did flow step 1 pass, and do the three `*_stk` runs match the old ones; (2) same12 and same12h: B2-B1 and B3-B2 at 12 -> 12; (3) ref14h: NNLOsat reference; (4) h5sgn; then PLAN.md "Next cycles".
Cycle 11, 2026-12-18T17:07Z, closed. Verdicts for EM1.8/2.0: H1 to H5 (parts with e_small >= 10 provisional where no second run exists, F-D1-008). Hard: H2 and part of H5; H1 and H3 open.
- Done: same8 (32 runs, F-Q4-013), hwhard complete (DN2LOGO394: the three bases within 90 keV at hw 12, 16, 20, F-Q4-012); both checked, numbers confirmed, wording corrected.
- Risk: all sets with an IMSRG space of emax 10 or more rely on OMP_STACKSIZE=1G passed from the submitting shell; hard10 and D1's crashF test that first. If hard10 crashes, cancel the rest.
- **For the director:** same12h was added against directive Q4.6, reason in DECISIONS.md. B4/B5 is left to Q2.
- Node-hours: cpu 216.3 of 500 including queued jobs, gpu 0 of 1500. No more needed.
