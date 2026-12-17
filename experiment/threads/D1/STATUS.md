Cycle 5, 2026-12-17T23:07Z, started.

All D1 tests are queued and nothing finished this cycle except build 27b2492 (CHECK passed); transform retest xform2, crash tests crashA-D are pending in the queue, triples validation waits for build 0fb82ab.

Cycle 4, 2026-12-17T22:25Z. Done criteria met: 2 of 2 (charter); director items: 2 closed or tested (dset, F-D1-003), 3 waiting for jobs.
- Transform: 27b2492 built and checked (builds/27b2492/CHECK exit 0); xform2 job 63384238 queued. Still do not use transform until USAGE.md announces it.
- Crash after step 0: crashA (openblas) 63382696, crashB (4 threads) 63382678, crashC (smaller emax) 63382679, crashD (gdb backtrace + ulimit -s unlimited / OMP_STACKSIZE=1G) 63384240, all pending. Q4: still do not resubmit es>=12 runs.
- Triples: build 0fb82ab (63382684) pending; tasks/D1-4-C/trival.runs (8 runs) is submitted next cycle.
- For Q3 and IMSRG(3) threads: use products/D1/BUILD (a5f1544) with NAT_occ_imsrg=true when OccNat3Cut > 0 (F-D1-003).
- Blocked by / needs: nothing. Node-hours: cpu 5.7 of 50 incl. queued (nat.py jobs), gpu 0.
