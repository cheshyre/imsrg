16O NNLOsat dE_N7 is flat with the three-body space from (6,9) to (8,9): D(B3) = -0.043 MeV, so |D| < 0.3 MeV and the verdict for B3 is FLAT; all 4 runs and all checks pass.

Task Q3-28-C. Done check: pass (T/data/nnlo89_cycle28.csv written, 4 of 4 runs rc 0; tables below).

Settings equal in each comparison: basis, e_big 10, default splitting, IMSRG(2) partner at the same e_small (R/q3-nnlo-a/i2-O16sat-<B>x10-e<6|8>). Energies MeV. All numbers derived from measured "Core Energy" last lines (script T/tools/cycle28_89.py, run with python3 -I). B2 has no (8,9) run by decision; B2 (6,9) values are in the csv only.

Step 2, D = dE_N7(8,9; e8) - dE_N7(6,9; e6):

| Basis | dE_N7 (6,9;e6) | dE_N7 (8,9;e8) | D |
|---|---|---|---|
| B1 | 3.0731 | 3.0818 | +0.0087 |
| B4 | 3.2704 | 3.1815 | -0.0889 |
| B3 | 3.7882 | 3.7451 | -0.0430 |
| B5 | 3.8092 | 3.8230 | +0.0138 |

Verdict (rule of DECISIONS.md, cycle 26): B3 |D| = 0.043 < 0.3 MeV -> dE_N7 FLAT with a growing three-body space.

Step 3:

| Basis | e_small step at (6,9): dE(e8)-dE(e6) | emax_3body step at e8: dE(8,9)-dE(6,9) |
|---|---|---|
| B1 | -0.0497 | +0.0584 |
| B4 | -0.1116 | +0.0227 |
| B3 | -0.0638 | +0.0208 |
| B5 | -0.0042 | +0.0180 |

|D(B4)| - |D(B1)| = +0.0802 MeV (derived). |D(B5)| - |D(B3)| = -0.0292 MeV (B5 against B3, not the charter pair).

Step 4, E(N7) at (8,9) e8: B1 -121.2690, B4 -121.3115, B3 -119.3087, B5 -119.2794. B4 - B1 = -0.0425; B5 - B3 = +0.0293.

Step 5, checks, all 12 N7 runs used (the 4 (8,9) runs plus 8 (6,9) partners, B1, B4, B3, B5): final ||eta|| < 1e-3 pass (max 9.918e-04, B3 (6,9) e8; the (8,9) runs 9.398e-04, 9.707e-04, 9.888e-04, 9.767e-04); "BCH_Transform not converged" count 0 in all; "Mass != Tr(rho)" count 0 in all. Overall pass. Wall per flow step of the (8,9) runs (wall_s from nat.py runs / flow rows): B1 59746/50 = 1195 s, B4 59377/50 = 1188 s, B3 53187/43 = 1237 s, B5 53218/43 = 1238 s (derived).

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle28_89.py, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/nnlo89_cycle28.csv, this file.

Not done or not verified: B2 (8,9) absent by decision (script lists it as unfinished, not a failure). The (6,9) B2 runs are in the csv but not in the tables.

Notes: dE_N7 and the e_small step are of order 0.05 to 0.11 MeV, larger than the (8,9) step in 3 of 4 bases.

Next: lead to record F-Q3 verdict for NNLOsat (8,9) flatness and decide whether B2 (8,9) is still needed.
