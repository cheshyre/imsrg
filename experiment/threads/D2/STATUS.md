Finished: the storage cut gives the same IMSRG(3)-N7 energy and radius as the projection reference in every finished pair; one part of check 3 stays open.

**Gap queue:** none (D2 is exempt by directive). No D2 job is pending or running; nothing to read after the gap.

Cycle 19, 2026-12-19T04:07Z, closed. Checks 1, 2, 4, 5 pass. Check 3 passes against the projection reference; against the m-scheme reference only for lists without repeated orbits.
- Done this cycle: job 63437602 (final-1) was already read in cycle 18. All 6 final runs compared again with c63d4c3: same energies, and the flow files differ only in time and memory, plus one last digit of ||H|| in f-s-fno (as in F-D2-018).
- **For Q3 and the director:** 43f9269 may be used with `threebody_cut=occnat` (F-D2-018). For dE and thesis lists use products/D2/BUILD (c63d4c3).
- For the director: `done` follows your directive; the open part of check 3 is in PARKED.md (about 0.03 node-hours and one worker task).
- Blocked by / needs: nothing. Node-hours: cpu 2.7 of 100 (nat.py), gpu 0 of 100.
