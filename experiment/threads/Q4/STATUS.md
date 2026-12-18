Cycle 11, 2026-12-18T17:07Z: started (collecting hwhard 004/005 and same8).
Waiting for jobs, gap queue in place and none of it started: new this cycle is that the 16O NNLOsat differences between B1, B2, and B3 change by less than 90 keV from hw 12 to 16 (F-Q4-012); the basis choice for NNLOsat stays open.
**Gap queue** (35 jobs pending, limits sum to 170 node-hours, ids in PLAN.md "Run sets"): hwhard 004/005 (DN2LOGO394 hw spread), same8 (equal spaces), h5sgn (signed ordering), hard10, same12, nat12, ref14h, ref14c (es >= 10 and references), hwhardr, hwhard10 (16O hw spread, hard), ca40hr, ca40h, ca40hr14 (40Ca, hard), hard12, eb16h (es 12, e_big 16, hard), ca48b3 (B3 in 48Ca).
**Read first after the gap:** (1) hard10: did flow step 1 pass, and do the three `*_stk` runs match the old ones; (2) same8: is the NNLOsat B1/B2/B3 spread a same-space effect; (3) ref14h and same12: NNLOsat reference; then PLAN.md "Next cycles".
Cycle 10, 2026-12-18T15:07Z. Verdicts for EM1.8/2.0: H1 to H5 (parts with e_small >= 10 provisional until the stack check). Hard: H2 and part of H5.
- Risk: all sets with e_small >= 10 rely on OMP_STACKSIZE=1G passed from the submitting shell; hard10 and D1's crashF test that first. If hard10 crashes, cancel the rest.
- **For the director:** the jobs have waited up to 10.5 h. B4/B5 is not queued: D1 has not announced the transform.
- Node-hours: cpu 215.4 of 500 including queued jobs, gpu 0 of 1500. No more needed.
