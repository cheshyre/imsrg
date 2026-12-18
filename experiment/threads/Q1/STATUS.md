Cycle 10, 2026-12-18T03:07Z, started.
The MP2 subspace failure for NNLOsat is established at hw 16 and emax 8 (F-Q1-007): the orbit signs of the MP2 and IMSRG(2) runs agree in all 19 pairs; the rest of the question waits for jobs.

Cycle 9, 2026-12-18T02:14Z, complete. Done criteria met: 1 of 2 (densities); ANSWER has subspace numbers for e_small 4, 6, 8, but not 10.

- New products: ten 16O densities at emax 8, `products/Q1/densities/O16_{EM1820,EM2020,EM2220,DN2LOGO394}_hw{12,20}_B0_ebig8_edens8` and `O16_NNLOsat_hw{12,14}_B0_ebig8_edens8`; the files at other hw are confirmed in ME_INVENTORY
- Findings: F-Q1-009 new (likely): the summed IMSRG(2) particle occupation in 16O changes by at most 1.3% between hw 12 and 20; F-Q1-008 reworded after a check (likely)
- Running: d12 (~hour 50), b0e8sb (Ca), hard10gpuCa; pending: mp2hw8, mp2e12, hard12gpu (new: emax 12 densities of 16O EM2220 and NNLOsat and 40Ca NNLOsat, for e_small 10)
- Next: task cards Q1-10-A (b0e8sb, Ca) and Q1-10-B (mp2hw8) are written; dispatch each when its job ends
- Blocked by / needs: nothing. Node-hours booked: cpu 71.7 of 600, gpu 33.3 of 4000 (nat.py, 02:08Z)
