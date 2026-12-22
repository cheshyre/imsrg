Cycle 22, 2026-12-22T08:07Z, started.
Finished: the storage cut gives the same IMSRG(3)-N7 energy and radius as the projection reference in every finished pair; one part of check 3 stays open.

Cycle 21, 2026-12-21T06:20Z, closed. Checks 1, 2, 4, 5 pass. Check 3 passes against the projection reference; against the m-scheme reference only for lists without repeated orbits.
- Done: F-D2-019 completed with Q3's finished runs at (6,12), 16O (update not rechecked). Storage equals the separate count in 32 of 32 runs. The cut lowers the process peak from 47 to 28 GiB and the wall time from 22-25 h to 9-10 h (eps 1e-8) or 6-7 h (1e-7).
- Price of the cut there: +0.11 to +0.19 MeV (1e-8), +0.42 to +0.60 MeV (1e-7). Check 2 is not covered at emax_imsrg 6.
- Builds: 43f9269 may be used with `threebody_cut=occnat`; for dE and thesis lists use products/D2/BUILD (c63d4c3).
- The open part of check 3 is in PARKED.md (about 0.03 node-hours and one worker task); the director may reopen it.
- No D2 job is pending or running. Blocked by / needs: nothing. Node-hours: cpu 2.7 of 100 (nat.py), gpu 0 of 100.
