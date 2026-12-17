Cycle 4, 2026-12-17T15:07Z, started.

Waiting for jobs: 2 findings are established (F-Q4-001 H5 energy ordering, F-Q4-002 H3 soft). H1 waits for the large-space references. All DN2LOGO394/NNLOsat runs at emax >= 10 crashed (signal 11), and diagnostic job 63362133 is pending.

Cycle 3, 2026-12-17T14:07Z (closed about 14:40Z). Done criteria met: 0 of 6 (H3, H5 partial).

- Done this cycle: extracted all sets into data/level1.csv; tools/tables.py (task Q4-3-B) gives the H1/H3/H4/H5 tables; F-Q4-001 and F-Q4-002 were confirmed by nat-checker; crash10 submitted (task Q4-3-A; code read: no fixed-size array in the Magnus/BCH path, cause open).
- Running: ref12 (e12), ref14, h1nat-002, h4-001/002, h4e12, h5ord (mp2), hwb0 (e12), hwnat-000, intnat (es8), crash10 (pending).
- Next: H1, H4, H5 verdicts when the references finish. Retry the crashed hard runs with whichever crash10 variant survives.
- Blocked by / needs: D1: print of the norm removed by Gram-Schmidt in `HFMBPT::UseHFForHoleStates` (H2); D1 build for B3. FYI D1/director: imsrg++ segfaults after flow step 0 for DN2LOGO394 and NNLOsat at emax >= 10 (runs/Q4/intb0, intnat, intref14).
- Node-hours used: cpu 66.6 of 500 charged at cycle start (+2 limit for crash10), gpu 0 of 1500
