Cycle 10, 2026-12-18T08:07Z: started.

Waiting for jobs: in 16O the IMSRG(3)-N7 correction with MP2 orbitals (B2) is flat in e_small from 6 to 10 at fixed (6,9) too (steps <= 0.003 MeV; B0 -0.027, -0.017; F-Q3-009, check running), but no three-body truncation is converged yet (F-Q3-008); next milestone is the hour-192 verdict table.

Cycle 9, 2026-12-18T05:20Z. Done criteria met: 1 of 2 (products/Q3/N7_COSTS.md).
- Done this cycle: collected (6,9) at e10 in B0/B2 and the IMSRG(2) partners of the frozen-HF14 control; F-Q3-009; no new jobs (more than 48 h are queued).
- Running: B0 e6 (6,12), B0/B2 e8 (6,12), frozen-HF14 N7 at e6 and e8. Pending: 16 jobs (q3-l3p3-*, q3-l3p4-*, q3-l3p5-m, q3-n7t5-*, q3-n7t6-xl, q3-spl-*, and others in nat.py jobs).
- Next: write up the frozen-HF14 control when e6 and e8 end (preliminary: not flat, about +0.05/+0.12/+0.17 MeV at e4/e6/e8), then B0 (6,12).
- Blocked by / needs: B4/B5 at e_big 14 needs D1's transform (still not working per USAGE.md).
- Node-hours: cpu 325.4 of 1300 (nat.py, including requests of queued jobs), gpu 0 of 500.
