# Plan of thread D1

## Question

Can the code write the MP2 one-body density, read a density back and build pure and hybrid natural orbitals from it, build frozen natural orbitals, and set the 3-body-cut occupations from it (T5: read-back reproduces built-in B1/B2 within 1e-6 MeV)? Since cycle 3 the director's service items come first: transform, crash after flow step 0, perturbative triples.

## Where we are

(a)-(d) and T5 established (F-D1-001..003); BUILD = a5f1544. Transform fix 27b2492 built (CHECK passed); xform2 queued (63384238). Crash: crashA/B/C queued, crashD (gdb backtrace + unlimited stack) queued (63384240). Triples: 0fb82ab build still pending; trival.runs written (tasks/D1-4-C), submit when built.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | read MP2 rho = built-in | T5 | |dE| < 1e-6 | confirmed (F-D1-001) |
| H2 | new builds leave old behavior unchanged | no new parameters | identical digits | confirmed e8c2cef, e0f6d48, a5f1544 |
| H3 | occ_nat lost in truncation; NAT_occ_imsrg restores | dset | D0 Omega_3 = 0, D1 = D2 | confirmed (F-D1-003) |
| H4 | transform carries a density through HO correctly | xform2 X_B1/X_B2 8->6 | E0 = -126.392345185 / -126.382450918 | open, xform2 63384238 queued |
| H5 | crash is libsci-related / thread-count / size | crashA / crashB / crashC | A passes / B passes / C passes | open (63382696, 63382678, 63382679) |
| H7 | crash is a thread/process stack overflow | crashD S_* (ulimit -s unlimited, OMP_STACKSIZE=1G) | S_* pass, G_* backtrace in a deep recursion or large local | open (63384240) |
| H6 | bch triples are independent of the Omega split | tri-O16-B0-e6, omega_norm_max 0.25 vs 0.05 vs no-split | agree within 5-10% | open (0fb82ab) |

## Next cycles

1. Cycle 5: read xform2 (H4) -> USAGE.md; read crashA-D (H5, H7), decide workaround (env/build) or code fix; submit trival (tasks/D1-4-C/trival.runs) once 0fb82ab CHECK passes.
2. Cycle 6: transform announced in USAGE.md if H4 holds; crash fix/workaround to Q4; triples to Q3.
3. Then item 6 (several truncations per run), parked hybrid occ_nat.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-b12, t5-write, t5-read, fno | T5, B3 | 16 | cpu-4x32 | 6 | done |
| xform | transform (a5f1544) | 4 | cpu-4x32 | 1.0 | done: O ok, X rc 1 (bug) |
| dset | (d) | 4 | cpu-4x32 | 1.0 | done |
| crashA/B/C | crash discrimination | 3+3+3 | cpu-8x16, cpu-32x4 | <1 | queued |
| xform2 | transform retest + IMSRG density reader | 4 | cpu-4x32 | 0.5 | queued 63384238 |
| crashD | gdb backtrace, stack size | 4 | 1 node script | 0.33 | queued |
| trival | triples bch validation | 8 | cpu-8x16 | 0.34 | runs file written, waits for build 0fb82ab |

## Stop rule

Charter done criteria met since cycle 2. `done` is not written while director items 1-4 are open.
