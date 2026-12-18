# Plan of thread D1

## Question

Can the code write the MP2 one-body density, read a density back and build pure and hybrid natural orbitals from it, build frozen natural orbitals, and set the 3-body-cut occupations from it (T5: read-back reproduces built-in B1/B2 within 1e-6 MeV)? Since cycle 3 the director's service items come first: transform, crash after flow step 0. Perturbative triples are parked (steering 2026-12-17).

## Where we are

(a)-(d) and T5 established (F-D1-001..003). Transform: exact at equal emax (F-D1-004) and at 8 -> 10 and 8 -> 14 (F-D1-009); BUILD = 916139d, announced in cycle 10. Crash: cause likely a thread stack overflow (F-D1-005), NN+3N runs submitted with the setting pass (F-D1-010). Open: the merged build 43f9269 (built, CHECK passed in cycle 11) with mset and the gate 63426646, and the control crashG. Triples parked by steering.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | read MP2 rho = built-in | T5 | |dE| < 1e-6 | confirmed (F-D1-001) |
| H2 | new builds leave old behavior unchanged | no new parameters | identical digits | confirmed e8c2cef, e0f6d48, a5f1544 |
| H3 | occ_nat lost in truncation; NAT_occ_imsrg restores | dset | D0 Omega_3 = 0, D1 = D2 | confirmed (F-D1-003) |
| H4 | transform carries a density through HO correctly | xform2, xform3, mset | known E0 | confirmed: equal emax (F-D1-004), 8 -> 10 and 8 -> 14 (F-D1-009) |
| H5 | crash depends on library / threads / size | crashA / crashB / crashC | A passes / B passes / C passes | A and C pass, B crashes: library and size, not threads |
| H7 | crash is a thread stack overflow | crashD, crashE, crashF, crashG | runs pass with a larger stack, same digits; 2 MB crashes | NN-only (F-D1-005) and NN+3N (F-D1-010) agree; control crashG queued |
| H8 | 43f9269 without new flags = old digits; recompute changes occ_nat only where orbitals were swapped or orthogonalized | mset | see Next cycles | queued |
| H6 | bch triples are independent of the Omega split | tri-O16-B0-e6, omega_norm_max 0.25 vs 0.05 vs no-split | agree within 5-10% | parked (steering 2026-12-17) |

## Next cycles

0. Read envcheck (63436685): OMP_STACKSIZE must be 1G in the job, else every queued set of Q4 that relies on the export is at risk: tell Q4 and the director at once. Read crashG (63428847): E8 (2 MB stacks) must crash, else the cause in F-D1-005 is wrong. X_B1_e14_s6 in msets (63426646) is the gate of the merged build at e_big 14; gate.txt says PASS or FAIL.

1. mset (H8), with `python3 tools/check_mset.py` (prints pass/fail, traces, changed occupations; written in cycle 11, parser tested on gset and dset runs):
   - H_B1_e8_s6 E0 = -126.392345185; D1_e8_s4 E0 = -121.742968581; D1r_e8_s4 = D1 if its out.txt shows no "_old ->" line.
   - D1hr_e8_s4: no reference energy. Holes must have occ_nat = the HF-basis diagonal of rho; the (2j+1)-weighted sum of the signed values must be 16.
   - S_nnlosat_B1_e8_s4: the recomputed values must equal the "_new ->" values, and occ_nat_imsrg must print their absolute values.
   - Y_B1_e10_s6 E0 = -126.417390051. T_B1_e10_s6 and P_B1_e10_s6: no reference energy; they must pass the trace check and end with a Core Energy line.
2. If mset and the gate pass: BUILD = 43f9269, announce it in USAGE.md for all 33 densities; if not, BUILD stays 916139d.
3. When Q2/d12ca48 ends, compare with runs/Q4/ref12/em1820_ca48_B0_e12 (tools/repeat_pairs.py), a GPU check at emax 12. Q4's hard10 (*_stk) is a second test of the setting.
4. GPU build: done. The offload does not support truncated natural-orbital spaces (F-D1-007); nothing more to do.
5. Then requests of Q2, Q3, Q4; then item 6 (several truncations per run; ask the director before more than two cycles); triples last (steering).

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-b12, t5-write, t5-read, fno | T5, B3 | 16 | cpu-4x32 | 6 | done |
| xform | transform (a5f1544) | 4 | cpu-4x32 | 1.0 | done: O ok, X rc 1 (bug) |
| dset | (d) | 4 | cpu-4x32 | 1.0 | done |
| crashA/B/C | crash discrimination | 3+3+3 | cpu-8x16, cpu-32x4 | 1.0 | done |
| xform2 | transform retest + IMSRG density reader | 4 | cpu-4x32 | 0.5 | done: 3 ok, 8->10 read 0 entries |
| xform3 | transform at different emax, 916139d | 4 | 1 node script | 1.25 | done, all equal (F-D1-009) |
| crashD | gdb backtrace, stack size | 4 | 1 node script | 0.33 | done |
| crashE | stack size scan, emax 12 | 8 | half node, shared | 0.25 | done: only E0 (2 MB stacks) crashed |
| xform3s | copy of xform3 (emax 10) | 2 | shared, 16 cores | 0 | cancelled |
| msets | X_B1_e14_s6 with 43f9269 | 1 | shared, 32 cores | 0.38 | queued 63426646, build done; 8 copies of mset runs cancelled |
| gset | merged source, transform 8 -> 10, recompute | 5 | gpu-shared-1x16 | 0.6 GPU | done, all passed on CPU code (F-D1-007) |
| crashG | control: 2 MB stacks must crash; emax 12 without setting | 2 | shared, 16 cores | 0.02 | queued 63428847 |
| crashFs | copy of crashF | 3 | shared | 0 | cancelled, crashF started |
| crashF | setting on NN+3N, repeat of ref12 runs | 4 | cpu-4x32 | 2.5 | 63406398, flows done (F-D1-010) |
| envcheck | does the exported setting reach the job | 1 | shared, 2 cpus | <0.01 | queued 63436685 |
| mset | merged build 43f9269, recompute, Q1 densities | 8 | 1 node script, 2 waves | 1.0 | queued 63410817, build done |
| trival | triples bch validation | 8 | cpu-8x16 | 0.34 | parked (steering), not submitted |

## Stop rule

Charter done criteria met since cycle 2. `done` is not written while director items 1-3 are open (item 4, triples, parked by steering).
