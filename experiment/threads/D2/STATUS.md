Cycle 21, 2026-12-21T06:07Z, started.
Finished: the storage cut gives the same IMSRG(3)-N7 energy and radius as the projection reference in every finished pair; one part of check 3 stays open.

Cycle 20, 2026-12-20T05:07Z, closed. Checks 1, 2, 4, 5 pass. Check 3 passes against the projection reference; against the m-scheme reference only for lists without repeated orbits.
- New (F-D2-019, checked): in Q3's 16O runs at emax_imsrg 6 the storage equals the separate count in 24 of 24 runs. Check 2 is not covered at emax_imsrg 6.
- **For Q3:** at (6,12) the cut lowers the process peak from 47 to 28 GiB (some runs unfinished); at (4,12) the peak stays at 8.3 GiB. See "Node memory" in products/D2/USAGE.md.
- Builds: 43f9269 may be used with `threebody_cut=occnat`; for dE and thesis lists use products/D2/BUILD (c63d4c3).
- The open part of check 3 is in PARKED.md (about 0.03 node-hours and one worker task); the director may reopen it.
- No D2 job is pending or running. Blocked by / needs: nothing. Node-hours: cpu 2.7 of 100 (nat.py), gpu 0 of 100.
