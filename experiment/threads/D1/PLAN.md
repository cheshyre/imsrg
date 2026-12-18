# Plan of thread D1

## Question

Can the code write the MP2 one-body density, read a density back and build pure and hybrid natural orbitals from it, build frozen natural orbitals, and set the 3-body-cut occupations from it (T5: read-back reproduces built-in B1/B2 within 1e-6 MeV)? Since cycle 3 the director's service items come first: transform, crash after flow step 0. Perturbative triples are parked (steering 2026-12-17).

## Where we are

(a)-(d) and T5 established (F-D1-001..003); BUILD = a5f1544. Transform: exact at equal emax (F-D1-004), different emax fixed in 916139d, build and test queued. Crash: thread stack overflow in LibSci dgemm, workaround OMP_STACKSIZE=1G announced (F-D1-005). Triples parked by steering.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | read MP2 rho = built-in | T5 | |dE| < 1e-6 | confirmed (F-D1-001) |
| H2 | new builds leave old behavior unchanged | no new parameters | identical digits | confirmed e8c2cef, e0f6d48, a5f1544 |
| H3 | occ_nat lost in truncation; NAT_occ_imsrg restores | dset | D0 Omega_3 = 0, D1 = D2 | confirmed (F-D1-003) |
| H4 | transform carries a density through HO correctly | xform2 | transform retest + IMSRG density reader | 4 | cpu-4x32 | 0.5 | done: 3 ok, 8->10 read 0 entries |
| xform3 | transform at different emax, 916139d | 4 | 1 node script | 1.25 | queued 63406309 (after build 63406292) |
| H5 | crash depends on library / threads / size | crashA / crashB / crashC | A passes / B passes / C passes | A and C pass, B crashes: library and size, not threads |
| H7 | crash is a thread stack overflow | crashD | gdb backtrace, stack size | 4 | 1 node script | 0.33 | done |
| crashE | stack size scan, emax 12 | 8 | half node, shared | 0.25 | queued 63406296 |
| crashF | setting on NN+3N, repeat of ref12 runs | 4 | cpu-4x32 | 2.5 | queued 63406398 |
| H6 | bch triples are independent of the Omega split | tri-O16-B0-e6, omega_norm_max 0.25 vs 0.05 vs no-split | agree within 5-10% | parked (steering 2026-12-17) |

## Next cycles

1. Cycle 7: read CHECK of 916139d, then xform3 (H4). If all three known answers hold: finding, BUILD = 916139d, announce e_big > e_dens in USAGE.md. If X holds and Y does not: look at the embedding of the truncated density.
2. Cycle 7: read crashE (H7): E0 must crash; put the smallest safe size into CRASH.md. Read crashF: F_em1820_o16_B0_e10 and _e12 must equal runs/Q4/ref12 in E0 (else finished runs at emax >= 9 are suspect: tell all threads at once); the two former crashers must pass step 1.
3. Then requests of Q2, Q3, Q4; then item 6 (several truncations per run) and the stale occ_nat (PARKED.md); triples last (steering).

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-b12, t5-write, t5-read, fno | T5, B3 | 16 | cpu-4x32 | 6 | done |
| xform | transform (a5f1544) | 4 | cpu-4x32 | 1.0 | done: O ok, X rc 1 (bug) |
| dset | (d) | 4 | cpu-4x32 | 1.0 | done |
| crashA/B/C | crash discrimination | 3+3+3 | cpu-8x16, cpu-32x4 | 1.0 | done |
| xform2 | transform retest + IMSRG density reader | 4 | cpu-4x32 | 0.5 | done: 3 ok, 8->10 read 0 entries |
| xform3 | transform at different emax, 916139d | 4 | 1 node script | 1.25 | queued 63406309 (after build 63406292) |
| crashD | gdb backtrace, stack size | 4 | 1 node script | 0.33 | done |
| crashE | stack size scan, emax 12 | 8 | half node, shared | 0.25 | queued 63406296 |
| crashF | setting on NN+3N, repeat of ref12 runs | 4 | cpu-4x32 | 2.5 | queued 63406398 |
| trival | triples bch validation | 8 | cpu-8x16 | 0.34 | parked (steering), not submitted |

## Stop rule

Charter done criteria met since cycle 2. `done` is not written while director items 1-3 are open (item 4, triples, parked by steering).
