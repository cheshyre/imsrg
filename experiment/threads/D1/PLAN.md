# Plan of thread D1

## Question

Can the code write the MP2 one-body density, read a density back and build pure and hybrid natural orbitals from it, build frozen natural orbitals, and set the 3-body-cut occupations from it (T5: read-back reproduces built-in B1/B2 within 1e-6 MeV)?

## Where we are

(a), (b), (c), (5) implemented (builds e8c2cef, e0f6d48, both CHECK passed). T5 passes at 8->6 for B1 and B2 (|dE0| < 1e-9 MeV, F-D1-001); 14->8 read-back runs finish about 14:40Z. Frozen NAT keeps HF holes exactly (F-D1-002). Open: reading IMSRG-basis densities (B4-B6) and (d).

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | Replacing the computed MP2 rho by the read one leaves everything else identical | T5: write at e_big, read back, B1 and B2 | |E_read - E_builtin| < 1e-6 MeV at 8->6 and 14->8 | open |
| H2 | New build leaves old behavior unchanged | baseline vs new build, B1/B2 without new parameters | identical digits | open |

## Next cycles

1. Cycle 1 (done): knowledge file, (a)+(b), (c)+(5), T5 runs, FNO runs, extraction, findings F-D1-001/002 to checkers.
2. Cycle 2: check build a1e4b71; submit the transform tests listed in DECISIONS.md (13:57Z entry) together with T5 bookkeeping; extract R_*_e14_s8 (rerun tools/extract.py); extend F-D1-001 to 14->8, checker; if pass: products/D1/BUILD (e0f6d48 after one 8->6 read-back run with it, or e8c2cef) and USAGE.md. Implement `NAT_density_basis=NAT` + `NAT_density_transform=<writer C.mat>` + writer emax (label map small->large, gamma_HO = C gamma C^T, knowledge file) for IMSRG densities; test: IMSRG(2) density at HF emax 8 (compute_obdm) read into a NAT 8->6 run, trace = A, and a self-consistency test reading a density written in the HO basis.
3. Cycle 3: (d) test: basis=HF, IMSRG3/perturbative_triples with OccNat3Cut and NAT_density_file, occ_nat from file printed; parked hybrid occ_nat item. Then serve Q2/Q4/Q5.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-b12 | baseline B1/B2 at 8->6 and 14->8 | 4 | cpu-4x32 | 1.5 | done |
| t5-write | new build, B1/B2 + write density | 4 | cpu-4x32 | 1.5 | done |
| t5-read | new build, B1/B2 from file | 4 | cpu-4x32 | 1.5 | 8->6 done, 14->8 running (63357866) |
| fno | B3 and B2 with build e0f6d48 | 4 | cpu-4x32 | 1.5 | done |

## Stop rule

`done` when T5 passes (|dE| < 1e-6 MeV for B1 and B2 at 16O, 8->6 and 14->8, checked by nat-checker) and `products/D1/BUILD` and `products/D1/USAGE.md` exist. Milestone hour 60. After that the thread serves Q2/Q4/Q5 requests, so `done` is written only after (c), (d), (5) as well, unless the director says otherwise.
