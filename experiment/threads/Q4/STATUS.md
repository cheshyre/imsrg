CYCLE 9 — 2026-12-18T14:07Z — started
Waiting for jobs: no new result this cycle; the answer is unchanged (B2 for EM1.8/2.0, where B3 is equivalent at e_small 6 and 8; open for hard interactions), and the crashed e_small >= 10 runs are queued again with D1's workaround.

Cycle 8, 2026-12-18T08:07Z. Verdicts for EM1.8/2.0: H1 to H5 (the parts of H1, H3, H4 that use e_small >= 10 are provisional until the stack check). Hard interactions: H2 only.
- Done: build 68e15ec passed its CHECK; submitted h5sgn, hard10, same12, nat12, ref14h, ref14c (OMP_STACKSIZE=1G); `tools/collect.sh` rebuilds all tables. F-Q4-008 rechecked: all numbers confirmed, two sentences and one digit corrected; whether B3 keeps a better space than B2 or only has another IMSRG(2) error is open (same8, same12 test it).
- Pending: those sets (11 jobs) and h5hard, hwhard, same8 (9 jobs).
- Next: `tools/collect.sh`, then PLAN.md "Next cycles", starting with whether the first e_small >= 10 run passes flow step 1.
- **For D1:** hard10 repeats three finished NN+3N B2 e_small 10 runs (16O, 40Ca, 48Ca) with the setting, a second test for wrong numbers next to crashF. `occ_nat` is stale in B1 after the re-sort (PARKED.md), which affects OccNat3Cut (Q3).
- **For Q1:** 16O HF emax 12 for NNLOsat and DN2LOGO394 (energies, no density) is queued on CPU (same12).
- Node-hours: cpu 124.4 of 500 including queued jobs, gpu 0 of 1500.
