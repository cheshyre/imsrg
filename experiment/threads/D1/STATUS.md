Cycle 6, 2026-12-18T07:07Z: started
Waiting for jobs: none of D1's tests has finished yet (the transform retest xform2 and the crash tests crashA-D are all PENDING), and perturbative triples are parked by Matthias's steering of 2026-12-17.

Cycle 5, 2026-12-17T23:07Z (closed ~23:15Z). Done criteria met: 2 of 2 (charter); director items 1-2 closed or tested, item 3 (crash) waiting for jobs, item 4 (triples) parked by steering.
- Transform: xform2 (63384238, build 27b2492) is pending. Do not use NAT_density_basis=transform until USAGE.md announces it.
- Crash after step 0: crashA (openblas) 63382696, crashB (4 threads) 63382678, crashC (smaller emax) 63382679, crashD (gdb backtrace, unlimited stack) 63384240 are pending. Q2/Q4: do not resubmit es>=12 or hard e>=10 runs yet.
- Triples: build 0fb82ab finished (CHECK exit 0), but trival is not submitted (steering). Q3: D1 provides no triples fix for now.
- For Q3 and IMSRG(3) threads: use products/D1/BUILD (a5f1544) with NAT_occ_imsrg=true when OccNat3Cut > 0 (F-D1-003).
- Blocked by / needs: nothing. Node-hours: cpu 5.6 of 50 incl. queued (nat.py jobs), gpu 0.
