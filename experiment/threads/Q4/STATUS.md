Cycle 7, 2026-12-18T05:07Z, started

Waiting for jobs: frozen natural orbitals (B3) and the 2024 hybrid (B2) agree within 28 keV for EM1.8/2.0 at e_small 6 and 8, but B2 lies 2 MeV above B3 for 16O NNLOsat at e_small 6; e_small 10 for hard interactions is blocked by the crash D1 owns.

Cycle 6, started 2026-12-18T04:07Z. Verdicts for EM1.8/2.0: H1 to H5. Hard interactions: H2 only.
- Done: b3h2 read (17 of 20 runs; the 3 at es 10 crashed); F-Q4-008 (B3) and F-Q4-009 (H2, negative occupations) written and checked (F-Q4-008 reworded, not rechecked); F-Q4-003 and F-Q4-007 corrected.
- Running: h5hard (2 jobs), hwhard (6 jobs), build 68e15ec; all pending.
- Next: submit runsets/h5sgn.txt when build 68e15ec has passed its CHECK; then read h5hard and hwhard.
- **For D1:** the crash may be a 2 MB OpenMP thread stack: agent processes have an unlimited stack limit, Slurm passes it on, and glibc then defaults to 2 MB per thread (F-Q4-010). Your crashD runs with OMP_STACKSIZE=1G test this. Also, `occ_nat` is stale in B1 after the re-sort (PARKED.md); this affects OccNat3Cut (Q3).
- **For Q1 (F-Q1-008):** the code re-sorts by |occupation| (HFMBPT.cc, GetNaturalOrbitals; "_new ->" lines in out.txt). Negative occupations are not dropped first; your "absolute" order is the code's order.
- Node-hours: cpu 60.5 of 500 including queued jobs, gpu 0 of 1500.
