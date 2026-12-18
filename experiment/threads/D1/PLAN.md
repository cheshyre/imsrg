# Plan of thread D1

## Question

Can the code write the MP2 one-body density, read a density back and build pure and hybrid natural orbitals from it, build frozen natural orbitals, and set the 3-body-cut occupations from it (T5: read-back reproduces built-in B1/B2 within 1e-6 MeV)? Since cycle 3 the director's service items come first: transform, crash after flow step 0. Perturbative triples are parked (steering 2026-12-17).

## Where we are

(a)-(d) and T5 established (F-D1-001..003); BUILD = a5f1544. Transform: exact at equal emax (F-D1-004); different emax fixed in 916139d (CHECK passed), xform3 queued. The matrices for Q1's B0 densities exist (F-D1-006). Merged build 43f9269 and its test set mset queued; it is the next BUILD. Crash: likely a thread stack overflow, workaround announced (F-D1-005), crashE and crashF queued. Triples parked by steering.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | read MP2 rho = built-in | T5 | |dE| < 1e-6 | confirmed (F-D1-001) |
| H2 | new builds leave old behavior unchanged | no new parameters | identical digits | confirmed e8c2cef, e0f6d48, a5f1544 |
| H3 | occ_nat lost in truncation; NAT_occ_imsrg restores | dset | D0 Omega_3 = 0, D1 = D2 | confirmed (F-D1-003) |
| H4 | transform carries a density through HO correctly | xform2 | transform retest + IMSRG density reader | 4 | cpu-4x32 | 0.5 | done: 3 ok, 8->10 read 0 entries |
| xform3 | transform at different emax, 916139d | 4 | 1 node script | 1.25 | queued 63406309 (build done) |
| H5 | crash depends on library / threads / size | crashA / crashB / crashC | A passes / B passes / C passes | A and C pass, B crashes: library and size, not threads |
| H7 | crash is a thread stack overflow | crashD | gdb backtrace, stack size | 4 | 1 node script | 0.33 | done |
| crashE | stack size scan, emax 12 | 8 | half node, shared | 0.25 | queued 63406296 |
| crashF | setting on NN+3N, repeat of ref12 runs | 4 | cpu-4x32 | 2.5 | queued 63406398 |
| H8 | 43f9269 without new flags = old digits; recompute changes occ_nat only where orbitals were swapped or orthogonalized | mset | see Next cycles | queued |
| H6 | bch triples are independent of the Omega split | tri-O16-B0-e6, omega_norm_max 0.25 vs 0.05 vs no-split | agree within 5-10% | parked (steering 2026-12-17) |

## Next cycles

1. builds/43f9269/CHECK, then mset (H8):
   - H_B1_e8_s6 E0 = -126.392345185; D1_e8_s4 E0 = -121.742968581; D1r_e8_s4 = D1 if its out.txt shows no "_old ->" line.
   - D1hr_e8_s4: no reference energy. Holes must have occ_nat = the HF-basis diagonal of rho; the (2j+1)-weighted sum of the signed values must be 16.
   - S_nnlosat_B1_e8_s4: the recomputed values must equal the "_new ->" values, and occ_nat_imsrg must print their absolute values.
   - Y_B1_e10_s6 E0 = -126.417390051. T_B1_e10_s6 and P_B1_e10_s6: no reference energy; they must pass the trace check and end with a Core Energy line.
2. xform3 (H4): X_B1 at emax 10 and 14 must give -126.392345185, Y_B1 at emax 10 -126.417390051. If both sets hold: finding and check, BUILD = 43f9269, announce e_big > e_dens in USAGE.md for Q2, Q3, and Q4. If X holds and Y does not: look at the embedding of the truncated density.
3. crashE (H7): E0 must crash; put the smallest safe size into CRASH.md. crashF: F_em1820_o16_B0_e10 and _e12 must equal runs/Q4/ref12 in E0 (else finished runs at emax >= 9 are suspect: tell all threads at once); the two former crashers must pass step 1. Q4's hard10 is a second test.
4. Then requests of Q2, Q3, Q4; then item 6 (several truncations per run; ask the director before more than two cycles); triples last (steering).

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-b12, t5-write, t5-read, fno | T5, B3 | 16 | cpu-4x32 | 6 | done |
| xform | transform (a5f1544) | 4 | cpu-4x32 | 1.0 | done: O ok, X rc 1 (bug) |
| dset | (d) | 4 | cpu-4x32 | 1.0 | done |
| crashA/B/C | crash discrimination | 3+3+3 | cpu-8x16, cpu-32x4 | 1.0 | done |
| xform2 | transform retest + IMSRG density reader | 4 | cpu-4x32 | 0.5 | done: 3 ok, 8->10 read 0 entries |
| xform3 | transform at different emax, 916139d | 4 | 1 node script | 1.25 | queued 63406309 (build done) |
| crashD | gdb backtrace, stack size | 4 | 1 node script | 0.33 | done |
| crashE | stack size scan, emax 12 | 8 | half node, shared | 0.25 | queued 63406296 |
| crashF | setting on NN+3N, repeat of ref12 runs | 4 | cpu-4x32 | 2.5 | queued 63406398 |
| mset | merged build 43f9269, recompute, Q1 densities | 8 | 1 node script, 2 waves | 1.0 | queued 63410817 (after build 63410782) |
| trival | triples bch validation | 8 | cpu-8x16 | 0.34 | parked (steering), not submitted |

## Stop rule

Charter done criteria met since cycle 2. `done` is not written while director items 1-3 are open (item 4, triples, parked by steering).
