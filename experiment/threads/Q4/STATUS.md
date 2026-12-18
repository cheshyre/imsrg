Cycle 8, 2026-12-18T08:07Z: started.
Waiting for jobs: no new result this cycle; the answer is unchanged (B2 for EM1.8/2.0, where B3 is equivalent at e_small 6 and 8; open for hard interactions, where e_small 10 is blocked by the crash D1 owns).

Cycle 7, 2026-12-18T05:07Z. Verdicts for EM1.8/2.0: H1 to H5. Hard interactions: H2 only.
- Done: submitted same8 (B1/B2/B3 without truncation at emax 8, 32 runs), which separates reference dependence from truncation; reading script tools/same_space.py ready. Recheck of the F-Q4-008 wording: in progress.
- Pending: build 68e15ec, h5hard (2 jobs), hwhard (6 jobs), same8 (1 job). The 48 h queue target is not met: the remaining work needs the crash fix or the build.
- Next: submit runsets/h5sgn.txt when build 68e15ec has passed its CHECK; read h5hard, hwhard, same8.
- **For D1:** the crash may be a 2 MB OpenMP thread stack (F-Q4-010, hypothesis); your crashD tests it. `occ_nat` is stale in B1 after the re-sort (PARKED.md), which affects OccNat3Cut (Q3).
- **For Q1 (F-Q1-008):** the code re-sorts by |occupation| (HFMBPT.cc, GetNaturalOrbitals; "_new ->" lines in out.txt). Negative occupations are not dropped first; your "absolute" order is the code's order.
- Node-hours: cpu about 60.5 of 500 including queued jobs, gpu 0 of 1500.
