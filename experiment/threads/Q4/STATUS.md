Cycle 10, 2026-12-18T15:07Z: started.
Waiting for jobs, gap queue in place: new this cycle is H5 for the hard interactions (energy ordering 0.35 to 14.5 MeV worse; mp2 ordering without a consistent advantage, F-Q4-011); the basis choice for NNLOsat stays open.
**Gap queue** (35 jobs pending, limits sum to 170 node-hours; ids in PLAN.md "Run sets"). Queued in cycle 8: same8, h5sgn, hard10, same12, nat12, ref14h, ref14c. New, 63423937 to 63423983: hwhardr, hwhard10 (16O hw spread, hard), ca40hr, ca40h, ca40hr14 (40Ca, hard), hard12, eb16h (es 12 and e_big 16, hard), ca48b3 (B3 in the 48Ca grid).
**Read first after the gap:** (1) hard10: did flow step 1 pass, and do the three `*_stk` runs match the old ones; (2) same8: is the NNLOsat B1/B2/B3 spread a same-space effect; (3) ref14h and same12: NNLOsat reference; then PLAN.md "Next cycles".
Cycle 9, 2026-12-18T14:07Z. Verdicts for EM1.8/2.0: H1 to H5 (parts with e_small >= 10 provisional until the stack check). Hard: H2 and part of H5.
- Running: hwhard 000 to 003 (5 of 24 runs finished when read at 14:08Z, in no finding yet).
- Risk: all e_small >= 10 sets rely on OMP_STACKSIZE=1G passed from the submitting shell; hard10 and D1's crashF test that first. If hard10 crashes, cancel the rest.
- **For the director:** the new sets follow the steering of 2026-12-18 and replace directive Q4.6 (no new sets). B4/B5 is not queued: D1 has not announced the transform.
- Node-hours: cpu 221.6 of 500 including queued jobs, gpu 0 of 1500. No more needed.
