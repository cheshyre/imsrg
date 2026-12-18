On track, waiting for jobs: for 16O at emax 8 the subspace comparison no longer depends on the orbit signs of different builds (same-build runs agree to 1e-15); the Ca half of this test is still running.

Cycle 9, 2026-12-18T02:12Z; two checks (F-Q1-007, F-Q1-009) still open. Done criteria met: 1 of 2 (densities); ANSWER has subspace numbers for e_small 4, 6, 8, but not 10.

- New products: ten 16O densities at emax 8 and other frequencies, `products/Q1/densities/O16_{EM1820,EM2020,EM2220,DN2LOGO394}_hw{12,20}_B0_ebig8_edens8` and `O16_NNLOsat_hw{12,14}_B0_ebig8_edens8`; the hw files are confirmed in ME_INVENTORY
- Submitted: hard12gpu (emax 12 densities of 16O EM2220, 16O NNLOsat, 40Ca NNLOsat; for e_small 10)
- Running: d12 (~hour 50), b0e8sb (Ca), hard10gpuCa; pending: mp2hw8, mp2e12, hard12gpu
- Next: task cards Q1-10-A (b0e8sb, Ca) and Q1-10-B (mp2hw8) are written; dispatch each when its job ends
- Blocked by / needs: nothing. Node-hours booked: cpu 71.7 of 600, gpu 33.3 of 4000 (nat.py, 02:08Z)
