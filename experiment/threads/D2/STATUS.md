Cycle 10, 2026-12-18T03:07Z: started.
Waiting for jobs: check 3 now passes for all 7 N7 commutators against the projection reference (F-D2-011, checked), and check 2 is the only check still missing; next milestone hour 144.

Cycle 9, 2026-12-18T02:11Z (closed). Done criteria met: checks 1, 4 (empty list), 3 (projection reference), 5 (dE, n(1-n), thesis lists). Partly: check 2 (energy only, 2 nontrivial cases), check 5 for E3max.

- Done this cycle: F-D2-011; D1's product a5f1544 merged with D2's cut (c63d4c3, not built yet); tools/check2.py reproduces the F-D2-008 table.
- Pending: fix9s 63393849 (radius test), unit-proj3 63393977, build 63393919, prodreg 63393973 (starts after the build); since cycles 6 to 8: lowE3f 63386920, chk2b 63386922, fix9 63386924, n7e4 63388844, e3proj 63391318, real4 63391337.
- Next: tools/check2.py on each finished set, fix9s first. If fix9s is complete and fix9 has not started: nat.py cancel fix9.
- Blocked by / needs: nothing. The regular queue has held D2's bundles for 3 h.
- FOR THE DIRECTOR: the size of the F-D2-009 error on IMSRG(3) radii is still unknown; fix9s measures it. A build for Q3 with both D1's orbitals and D2's cut is queued.
- Node-hours used: cpu 7 of 100 before this cycle (about 0.7 requested in it), gpu 0 of 100.
