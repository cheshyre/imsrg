The B3 (6,9) e6 run finished and passes all checks; dE_N7 for B3 at (6,9) is 6.262941 MeV (e6) and 5.987574 MeV (e8), a step e6 -> e8 of -0.275367 MeV, and no other row changed.

Task Q3-29-A. Done check: partly pass. T/data/ca69_cycle29.csv has 10 q3-ca-69 N7 runs with finished = yes (grep of "run N7" rows); the card's "14" matches `nat.py runs` (10 N7 + 4 wns runs), but the script only reads the 10 N7 runs, so 14 cannot appear in the csv. No unfinished run remains (script prints UNFINISHED: []). RESULT.md holds the B3 row.

T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3, R = /pscratch/sd/h/heinzm/nat-study/runs/Q3. Energies in MeV. Source of all numbers: T/data/ca69_cycle29.csv (from T/tools/cycle29_ca69.py, a copy of cycle28_ca69.py with only the output name changed).

Step 2: checks of R/q3-ca-69/n7-Ca40sat-B3x10-e6-t6-E9 (measured): PASS.
| Check | Value |
|---|---|
| rc | 0 (also `nat.py runs`: done, wall 13479 s) |
| final eta norm | 8.785e-4 (< 1e-3) |
| "BCH_Transform not converged" | 0 |
| "Mass != Tr(rho)" | 0 |
| EHF | -94.5768920 |
Final E(N7) = -266.436164 (measured; last flow row at s=13.84280). Cycle 28 last running row was -266.436013 at s=11.34280.

Step 3: B3 row (derived)
| Quantity | Value |
|---|---|
| E(N7) (6,9) e6 / e8 | -266.436164 / -308.172402 (measured) |
| E(IMSRG(2)) e6 / e8 | -272.699105 / -314.159976 (measured) |
| dE_N7 (6,9) e6 / e8 | 6.262941 / 5.987574 |
| step dE_N7 e6->e8 (6,9) | -0.275367 (at (4,9): -0.100474) |
| step E(IMSRG(2)) e6->e8 | -41.460871 |
| step E(N7) e6->e8 (6,9) | -41.736238 |
| truncation step (4,9)->(6,9) of dE_N7, e6 / e8 | 2.471194 / 2.296301 |
| ratio to B2's truncation step, e6 / e8 | 1.0248 / 1.0111 |

Step 4: table (6,9), all values derived from T/data/ca69_cycle29.csv
| Basis | dE_N7 e6 | dE_N7 e8 | step dE_N7 e6->e8 | step E(IMSRG(2)) | step E(N7) |
|---|---|---|---|---|---|
| B1 | 6.109919 | 5.786616 | -0.323303 | -45.838495 | -46.161798 |
| B4 | 6.503932 | 6.144931 | -0.359001 | -39.888504 | -40.247505 |
| B2 | 6.064010 | 5.859016 | -0.204994 | -45.936679 | -46.141673 |
| B5 | 6.453598 | 6.212092 | -0.241506 | -40.146952 | -40.388458 |
| B3 | 6.262941 | 5.987574 | -0.275367 | -41.460871 | -41.736238 |

Truncation step (4,9)->(6,9) of dE_N7 (e6 / e8): B1 2.453480/2.254441, B4 2.653945/2.453060, B2 2.411324/2.271022, B5 2.508185/2.373042, B3 2.471194/2.296301.

Other rows changed? No. Rows of all non-B3 bases in ca69_cycle29.csv are identical to ca69_cycle28.csv (checked with cmp on the csv lines without B3). The B1/B2/B4/B5 rows above equal the cycle 28 table.
All other (6,9) and (4,9) runs' checks pass again (eta < 1e-3, bch 0, mass 0, EHF -94.5768920 in every finished run; script CHECKS section). B3 e6 eta 8.785e-4 is not near the limit.

Jobs submitted: none.
Files written: T/tools/cycle29_ca69.py, T/data/ca69_cycle29.csv, T/tasks/Q3-29-A/RESULT.md.

Not done or not verified: the "14 runs" count in the card (script covers 10 N7 runs; wns runs are not in it).

Notes: B3 e6->e8 step of dE_N7 at (6,9) (-0.275) lies between the B2 (-0.205) and B1 (-0.323) values, 2.7 times its (4,9) step.

Next: use the completed B3 row in the (6,9) comparison of the answer.
