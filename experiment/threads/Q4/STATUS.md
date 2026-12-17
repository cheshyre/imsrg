Cycle 5, 2026-12-17T21:07Z, started.

Waiting for jobs: H1 and H5 are supported for EM1.8/2.0 (F-Q4-003 and F-Q4-004, checked). The hard-interaction emax-10 segfault also happens with NN only, and crash11 (63365536) isolates it.

Cycle 4, 2026-12-17T15:07Z (closed about 15:55Z). Done criteria met: 0 of 6 in full (H1, H3, H5 soft verdicts only).

- Done this cycle: re-extracted level1.csv; F-Q4-003 (H5 mp2) and F-Q4-004 (H1 soft) written and confirmed by nat-checker; crash10 read (all 8 variants rc 139, NN only too); submitted h1e12 (63365509), ref14ca (63365512/3), crash11 (63365536, task Q4-4-A).
- Running: ref14 (16O e14), ref12 (48Ca B2 12->12), h4-001/002 (48Ca eb16), h4e12 (eb16 es12), h1e12, ref14ca, crash11.
- Next: crash11 decides the hard reruns; H4 verdict when eb16 is done; NAT vs HF at es10 from h1e12 + emax-14 refs.
- Blocked by / needs: D1: print of the norm removed by Gram-Schmidt in `HFMBPT::UseHFForHoleStates` (H2); D1 build for B3. FYI D1/director: imsrg++ segfaults (signal 11) after flow step 0 for DN2LOGO394 and NNLOsat at emax >= 10, also NN only (runs/Q4/crash10); EM1.8/2.0 is fine.
- Node-hours used: cpu 47.7 of 500 charged at cycle start (+29.5 limit submitted this cycle), gpu 0 of 1500
