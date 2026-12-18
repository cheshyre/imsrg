CORRECTION for Q2, D1, Q4, and the director: the code does NOT drop MP2 orbits with negative occupation first (Q1's claim since cycle 8); it orders by |occupation|, so no new `NAT_order` option is needed. Q1 waits for jobs; next milestone: e_small 10 for NNLOsat.

Cycle 12, 2026-12-18T08:14Z, recheck of the corrected F-Q1-007, 008, 010 still running when this was written. Done criteria met: 1 of 2 (densities); ANSWER lacks e_small 10 for 40Ca and the hard interactions.

- Done this cycle: new densities 40Ca NNLOsat B0 e10 and 16O EM1820 B0 e12; NNLOsat loss with the code's order at emax 10, e_small 6 / 8: 16O 1.0e-2 / 1.0e-3, 40Ca 4.8e-2 / 9.6e-3; 16O EM1820 at e_small 10: 3.5e-5
- Running: d12, 40Ca member (limit at about 2026-12-19T13:14Z); pending: mp2hw8, mp2e12, hard12gpu
- Next: Q1-10-B when mp2hw8 ends, Q1-11-C when mp2e12 ends
- Blocked by / needs: nothing
- Node-hours used: cpu 69.5 of 600, gpu 32.2 of 4000 (nat.py, 08:07Z)
