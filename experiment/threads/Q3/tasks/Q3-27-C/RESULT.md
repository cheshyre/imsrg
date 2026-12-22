At e_big 14 the 40Ca B3x14 and BFx14 N7 corrections still move with e_small (route miss 0.117 and 0.198 MeV at e6; 0.027 and 0.069 at e8), and 16O B3x14 behaves like B2/B5x14 (e6->e8 dE_N7 step 0.000010 and -0.002302 MeV in (4,12) and (6,9)); all 18 runs pass the checks.

Task Q3-27-C. Done check: pass (T/data/eb14_cycle27.csv exists, 18/18 runs pass step 4; tables below).

All numbers measured (Core Energy of out.txt) or derived (differences of measured values). Energies in MeV. Tool: T/tools/cycle27_eb14.py, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3. Run dirs: R/q3-eb14/<run> (R = /pscratch/sd/h/heinzm/nat-study/runs/Q3); every row of the CSV carries its dirs. The values are in T/data/eb14_cycle27.csv.

Step 2, 40Ca NNLOsat (4,9), e_big 14 (all measured/derived from R/q3-eb14/{i2,n7}-Ca40sat-{B3,BF}x14-e{6,8,10}[-t4-E9]):

| basis | e | E(I2) | E(N7) | dE_N7 |
|---|---|---|---|---|
| B3x14 | 6 | -272.429039 | -268.664972 | 3.764067 |
| B3x14 | 8 | -314.598690 | -310.924196 | 3.674494 |
| B3x14 | 10 | -324.588146 | -320.940830 | 3.647316 |
| BFx14 | 6 | -274.620561 | -270.754354 | 3.866207 |
| BFx14 | 8 | -315.857658 | -312.120247 | 3.737411 |
| BFx14 | 10 | -324.322318 | -320.654209 | 3.668109 |

| basis | step 6->8 | step 8->10 | step 6->10 | T_I2(6) | T_N7(6) | T_I2(8) | T_N7(8) | miss(6) | miss(8) |
|---|---|---|---|---|---|---|---|---|---|
| B3x14 | -0.089573 | -0.027178 | -0.116751 | 52.159107 | 52.275858 | 9.989456 | 10.016634 | 0.116751 | 0.027178 |
| BFx14 | -0.128796 | -0.069302 | -0.198098 | 49.701757 | 49.899855 | 8.464660 | 8.533962 | 0.198098 | 0.069302 |

(steps = of dE_N7; T(B,e) = E(B,e) - E(B,10); miss(e) = dE_N7(e) - dE_N7(10).)

BFx14 - B3x14 (same e_big 14, (4,9)):

| e | E(I2) | E(N7) | dE_N7 |
|---|---|---|---|
| 6 | -2.191522 | -2.089382 | 0.102140 |
| 8 | -1.258968 | -1.196051 | 0.062917 |
| 10 | 0.265828 | 0.286621 | 0.020793 |

Different e_big (14 minus 10; e_big 10 rows from T/data/ca_e10_cycle26.csv; B3x10 only at e6, e8 because its e10 row was still "running" there):

| comparison | e | E_N7 diff | dE_N7 diff |
|---|---|---|---|
| B3x14 - B3x10 | 6 | 0.242386 | -0.027680 |
| B3x14 - B3x10 | 8 | -0.455493 | -0.016779 |
| BFx14 - B5x10 | 6 | -0.054720 | -0.079206 |
| BFx14 - B5x10 | 8 | -1.167298 | -0.101639 |
| BFx14 - B5x10 | 10 | -2.992058 | -0.109017 |

Step 3, 16O EM1.8/2.0, e_big 14, default splitting (dirs: B3x14 in R/q3-eb14; B5x14, B4x14 in R/q3-l4; B1, B2 as in T/data/total_em_cycle21.csv ebig14 rows: R/q3-l4, q3-n7t3-m/-l, q3-tri-nat; labelled B1x14, B2x14 here but their run names carry no "x14"):

| basis | space | E(I2) e6 | E(N7) e6 | dE e6 | E(N7) e8 | dE e8 | step e6->8 of dE |
|---|---|---|---|---|---|---|---|
| B3x14 | (4,12) | -126.553495 | -126.683050 | -0.129555 | -127.157537 | -0.129545 | 0.000010 |
| B3x14 | (6,9) | -126.553495 | -126.428019 | 0.125476 | -126.904818 | 0.123174 | -0.002302 |
| B5x14 | (4,12) | -126.584410 | -126.700603 | -0.116193 | -127.177746 | -0.114527 | 0.001666 |
| B5x14 | (6,9) | -126.584410 | -126.457703 | 0.126707 | -126.937913 | 0.125306 | -0.001401 |
| B2 | (4,12) | -126.546535 | -126.677118 | -0.130583 | -127.130846 | -0.131254 | -0.000671 |
| B2 | (6,9) | -126.546535 | -126.422325 | 0.124210 | -126.877312 | 0.122280 | -0.001930 |

E(I2) e8 for B3x14: -127.027992 (both spaces); the CSV has the e8 I2 of all bases. Truncation step dE_N7 (6,9)-(4,12): B3x14 0.255031 (e6), 0.252719 (e8); B5x14 0.242900, 0.239833; B2 0.254793, 0.253534; B4x14 0.242281, 0.236114; B1 0.251736, 0.248239.

| comparison | space | E_N7 e6 | E_N7 e8 | dE_N7 e6 | dE_N7 e8 | \|step B3\|-\|step partner\| (e6->e8) |
|---|---|---|---|---|---|---|
| B3x14 - B5x14 | (4,12) | 0.017553 | 0.020209 | -0.013362 | -0.015018 | -0.001656 |
| B3x14 - B5x14 | (6,9) | 0.029684 | 0.033095 | -0.001231 | -0.002132 | 0.000901 |
| B3x14 - B2 | (4,12) | -0.005932 | -0.026691 | 0.001028 | 0.001709 | -0.000661 |
| B3x14 - B2 | (6,9) | -0.005694 | -0.027506 | 0.001266 | 0.000894 | 0.000372 |

B4x14 and B1 partner rows are in the CSV (e.g. \|step B3\|-\|step B4x14\| = -0.003683 (4,12), -0.007558 (6,9); vs B1 = -0.003137, -0.004342).

args.txt diff, n7-O16-B3x14-e6-t4-E12 (R/q3-eb14) vs n7-O16-B5x14-e6-t4-E12 (R/q3-l4); differing keys: NAT_density_basis (absent | transform), NAT_density_emax (absent | 12), NAT_density_file (absent | Q1 O16_EM1820_B0_ebig12_edens12 OBDM), NAT_density_transform (absent | Q1 mp2e10 O16_EM1820_MP2_e12 C_HO2HF.mat), NAT_frozen (true | absent), use_HF_reference_in_NAT (absent | true), plus flowfile, intfile, scratch (names only).

Step 4 checks (18 runs in R/q3-eb14): all rc 0; final ||eta|| 8.5e-4 to 1.0e-3 (max 9.996e-04, n7-O16-B3x14-e8-t6-E9, close to the 1e-3 limit); 0 "Mass != Tr(rho)" lines; 0 "BCH_Transform not converged" lines in every run. EHF of all 12 40Ca runs = -95.5456413 (equal for B3x14 and BFx14, equal to Q5's value); EHF of the 6 16O runs = -90.3188861. Result: PASS for all 18.

Jobs submitted: none.
Files written: T/tools/cycle27_eb14.py, T/data/eb14_cycle27.csv, T/tasks/Q3-27-C/RESULT.md.

Not done or not verified: B1/B2 e_big 14 run dirs taken from T/data/total_em_cycle21.csv, not re-checked for rc or eta here (energies re-read from their out.txt); B4x14/B5x14 partner runs not re-checked for eta.

Notes: B3x14 and B5x14 differ in the NAT keys (B3x14 uses NAT_frozen=true; B5x14 uses NAT_density_* transform with use_HF_reference_in_NAT), as designed.
Notes: several final ||eta|| values lie within 1% of the 1e-3 limit.

Next: Compare route miss at e6 for B3x14 (0.117) against B3x10 once the B3x10 e10 row exists, to see if e_big 14 changes the e_small step.
