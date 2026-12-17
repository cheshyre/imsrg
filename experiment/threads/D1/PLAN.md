# Plan of thread D1

## Question

Can the code write the MP2 one-body density, read a density back and build pure and hybrid natural orbitals from it, build frozen natural orbitals, and set the 3-body-cut occupations from it (T5: read-back reproduces built-in B1/B2 within 1e-6 MeV)?

## Where we are

Cycle 1: nothing built yet. Hook point for (a)/(b) is `HFMBPT::GetNaturalOrbitals` -> `GetDensityMatrix` (src/HFMBPT.cc:36); the hybrid and ordering logic sit downstream and need no change.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | Replacing the computed MP2 rho by the read one leaves everything else identical | T5: write at e_big, read back, B1 and B2 | |E_read - E_builtin| < 1e-6 MeV at 8->6 and 14->8 | open |
| H2 | New build leaves old behavior unchanged | baseline vs new build, B1/B2 without new parameters | identical digits | open |

## Next cycles

1. Cycle 1: A knowledge file; B baseline reference runs B1/B2 at 8->6 and 14->8; C implement (a)+(b) in `agents/density-io`, commit, submit build.
2. Cycle 2: if the build CHECK passes: T5 bundle W (new build, B1+write and B2+write at 8->6 and 14->8), bundle R (--after W: read-back B1/B2). If it fails: fix in the same checkout.
3. Cycle 3+: evaluate T5 (finding + checker), product files BUILD/USAGE.md; then (c) frozen NAT, (d) occupations for 3-body cuts, (5) printed removed norm in the hybrid orthogonalization; transform for IMSRG-basis densities.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-b12 | baseline B1/B2 at 8->6 and 14->8 | 4 | cpu-4x32 | 1.5 | cycle 1 |
| t5-write | new build, B1/B2 + write density | 4 | cpu-4x32 | 1.5 | after build |
| t5-read | new build, B1/B2 from file | 4 | cpu-4x32 | 1.5 | after t5-write |

## Stop rule

`done` when T5 passes (|dE| < 1e-6 MeV for B1 and B2 at 16O, 8->6 and 14->8, checked by nat-checker) and `products/D1/BUILD` and `products/D1/USAGE.md` exist. Milestone hour 60. After that the thread serves Q2/Q4/Q5 requests, so `done` is written only after (c), (d), (5) as well, unless the director says otherwise.
