# Plan of thread D1

## Question

Can the code write the MP2 one-body density, read a density back and build pure and hybrid natural orbitals from it, build frozen natural orbitals, and set the 3-body-cut occupations from it (T5: read-back reproduces built-in B1/B2 within 1e-6 MeV)?

## Where we are

T5 passed and checked at 8->6 and 14->8 (F-D1-001 established); products/D1 written (BUILD e8c2cef): charter done criteria met at hour ~1.5. Frozen NAT done (F-D1-002). Open: densities from another basis (transform, untested) and (d), where code reading found occ_nat lost on truncation (F-D1-003); build a5f1544 adds NAT_occ_imsrg and contains all features.

## Hypotheses under test

| ID | Hypothesis | Test | Expected if true | Status |
|---|---|---|---|---|
| H1 | Replacing the computed MP2 rho by the read one leaves everything else identical | T5: write at e_big, read back, B1 and B2 | |E_read - E_builtin| < 1e-6 MeV at 8->6 and 14->8 | confirmed (F-D1-001) |
| H2 | New build leaves old behavior unchanged | baseline vs new build, B1/B2 without new parameters | identical digits | confirmed for e8c2cef (W = baseline E0) and e0f6d48 (B2n = B2); a5f1544 via O_B1_e8_s6 |
| H3 | occ_nat is lost in the truncation; NAT_occ_imsrg restores it | dset D0..D3 | D1 prints fractional occ_nat_imsrg and kept > 0; D0 energy differs from D1 (IMSRG(3) part cut away); D2 = D1 within 1e-6 MeV | open |
| H4 | transform path carries a density through HO correctly | xform X_B1/X_B2 8->6 | E0 = -126.392345185 / -126.382450918 | open |

## Next cycles

1. Cycle 1 (done): knowledge file, (a)+(b), (c)+(5), T5 runs, FNO runs, findings F-D1-001/002.
2. Cycle 2 (done): T5 14->8 extracted and checked; products/D1; (d) code read -> F-D1-003; NAT_occ_imsrg in a5f1544 (build 63362817 pending); cards D1-2-D (submit xform + dset) ready.
3. Cycle 3 (when build a5f1544 finishes): dispatch D1-2-D. Then, when xform finishes: check H4 and H2, submit the reader Y_B1_e8_s6 of O_B1_e8_s6's `_OBDM.dat` + `C.mat` (trace 16); when dset finishes: H3, F-D1-003 to checker, tell the director if confirmed (affects other threads' IMSRG(3) runs). Then move BUILD to a5f1544 and extend USAGE.md.
4. Afterwards: parked hybrid occ_nat; serve Q2/Q4/Q5 requests; charter item 6 (several truncations per run) only if asked.

## Run sets

| Set | Purpose | Runs | Layout | Node-hours | State |
|---|---|---|---|---|---|
| ref-b12 | baseline B1/B2 at 8->6 and 14->8 | 4 | cpu-4x32 | 1.5 | done |
| t5-write | new build, B1/B2 + write density | 4 | cpu-4x32 | 1.5 | done |
| t5-read | new build, B1/B2 from file | 4 | cpu-4x32 | 1.5 | done |
| xform | transform round trip, 8->10 map, IMSRG density writer (a5f1544) | 4 | cpu-4x32 | 1.0 | card D1-2-D, waits for build |
| dset | (d): IMSRG(3) 8->4 OccNat3Cut, NAT_occ_imsrg off/on/file/no cut (a5f1544) | 4 | cpu-4x32 | 1.0 | card D1-2-D, waits for build |
| fno | B3 and B2 with build e0f6d48 | 4 | cpu-4x32 | 1.5 | done |

## Stop rule

`done` when T5 passes (|dE| < 1e-6 MeV for B1 and B2 at 16O, 8->6 and 14->8, checked by nat-checker) and `products/D1/BUILD` and `products/D1/USAGE.md` exist. Milestone hour 60. After that the thread serves Q2/Q4/Q5 requests, so `done` is written only after (c), (d), (5) as well, unless the director says otherwise.
