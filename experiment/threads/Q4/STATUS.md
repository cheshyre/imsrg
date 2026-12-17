Cycle 3, 2026-12-17T14:07Z, started.

Waiting for jobs: b0small is back (6/6 ok, data/b0small.csv); 15 EM1.8/2.0 jobs run and 6 new DN2LOGO394/NNLOsat 16O jobs are queued; first H1/H3/H5 verdicts next cycle.

Cycle 2, 2026-12-17T13:20Z. Done criteria met: 0 of 6.

- Done this cycle: extracted b0small (measured, e.g. 16O B0 e8 E_IMSRG -126.886485 MeV, runs/Q4/b0small/em1820_o16_B0_e8); fixed extract.py for production logs (no timestamp prefix); submitted intb0, intnat, intref14 (Q1 ME_INVENTORY.md lists both interactions; jobs 63358839-63358846, 31.5 node-hours limit).
- Running: ref12, ref14, h1nat, h5ord, h4, h4e12, hwb0, hwnat (15 jobs); intb0/intnat/intref14 pending.
- Next: extract all finished sets into data/level1.csv; H1, H3, H5 verdicts and findings to nat-checker.
- Blocked by / needs: D1: print of the norm removed per orbital by Gram-Schmidt in `HFMBPT::UseHFForHoleStates` (H2); D1 build for B3. Queue holds < 48 h of work because the remaining items wait on D1.
- Node-hours used: cpu 99.7 of 500 requested/charged by nat.py, gpu 0 of 1500
