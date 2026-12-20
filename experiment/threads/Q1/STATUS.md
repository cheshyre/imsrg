Cycle 15, 2026-12-20T05:07Z, started. Cycle 14 was cut off without a record.

On track, waiting for jobs; next milestone: e_small 10 for the hard interactions (needs emax 12 densities), then the final ANSWER.

**Gap queue** (9 jobs, all pending at 2026-12-19T00:08Z): hard12gpu 63393852, 853, 854 (16O EM2220, 16O NNLOsat, 40Ca NNLOsat) and hard12gpu2 63457903, 906, 907, 908, 910 (16O EM2020, 16O DN2LOGO394, 40Ca EM2020, EM2220, DN2LOGO394): IMSRG(2) densities at emax 12, GPU, limit 36 h each; mp2e12h 63457911: MP2 partners of the second set. Together they answer: how much the MP2 orbitals lose at e_small 10 for the hard interactions. Read first after the gap: cards Q1-14-A, then Q1-14-B.

Cycle 13, 2026-12-19T00:15Z, complete. Done criteria met: 1 of 2 (densities); ANSWER lacks e_small 10 for the hard interactions.

- Done this cycle: new density 40Ca EM1820 B0 e12; its MP2 loss at e_small 10 is 1.7e-4 (F-Q1-011, established); largest angles at e_small 6: 5 to 10 deg (EM1.8/2.0), 51 to 63 deg (NNLOsat) (F-Q1-012); in 16O the rise of the MP2 loss in the EM series holds at hw 12 to 20 (F-Q1-009)
- Blocked by / needs: nothing. Risk: 57 GiB per run in a 64 GB GPU slot; if a run is killed for memory, use cpu-2x64
- Node-hours: cpu 55.1 of 600, gpu 77.2 of 4000 (nat.py, booked time included)
