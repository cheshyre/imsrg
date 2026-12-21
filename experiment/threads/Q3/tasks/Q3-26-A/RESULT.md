Done: 40Ca NNLOsat tables written for B1, B4, B2, B5 at e_small 6, 8, 10 (all 24 runs pass checks); B3 at e10 is running and left empty.

Task Q3-26-A. Done check: pass (T/data/ca_e10_cycle26.csv exists; step 4 checks PASS for all 28 finished runs; the n7-Ca40sat-B3x10-e10-t4-E9 run has no rc, so B3 e10 cells say "running").

All values measured (Core Energy, last occurrence in out.txt) or derived (differences). Energies in MeV, default splitting (4,9). Sources: R/q3-ca-nnlo2/{i2,n7}-Ca40sat-B?x10-e{6,8}[-t4-E9] and R/q3-nnlo-e10/{i2,n7}-Ca40sat-B?x10-e10[-t4-E9] (R = /pscratch/sd/h/heinzm/nat-study/runs/Q3); per-value run directories in T/data/ca_e10_cycle26.csv.

Table 1: E(IMSRG(2)), E(N7), dE_N7 (measured; dE derived)

| Basis | e | E(I2) | E(N7) | dE_N7 |
|---|---|---|---|---|
| B1 | 6 | -272.443876 | -268.787437 | 3.656439 |
| B1 | 8 | -318.282371 | -314.750196 | 3.532175 |
| B1 | 10 | -326.427632 | -322.924804 | 3.502828 |
| B4 | 6 | -280.640728 | -276.790741 | 3.849987 |
| B4 | 8 | -320.529232 | -316.837361 | 3.691871 |
| B4 | 10 | -326.462192 | -322.842980 | 3.619212 |
| B2 | 6 | -266.896736 | -263.244050 | 3.652686 |
| B2 | 8 | -312.833415 | -309.245421 | 3.587994 |
| B2 | 10 | -321.483904 | -317.900658 | 3.583246 |
| B5 | 6 | -274.645047 | -270.699634 | 3.945413 |
| B5 | 8 | -314.791999 | -310.952949 | 3.839050 |
| B5 | 10 | -321.439277 | -317.662151 | 3.777126 |
| B3 | 6 | -272.699105 | -268.907358 | 3.791747 |
| B3 | 8 | -314.159976 | -310.468703 | 3.691273 |
| B3 | 10 | running | running | running |

Table 2: steps of dE_N7 (derived)

| Basis | 6->8 | 8->10 | 6->10 |
|---|---|---|---|
| B1 | -0.124264 | -0.029347 | -0.153611 |
| B4 | -0.158116 | -0.072659 | -0.230775 |
| B2 | -0.064692 | -0.004748 | -0.069440 |
| B5 | -0.106363 | -0.061924 | -0.168287 |
| B3 | -0.100474 | running | running |

Table 3: T(B,e) = E(B,e) - E(B,10) (derived)

| Basis | I2 e6 | I2 e8 | N7 e6 | N7 e8 |
|---|---|---|---|---|
| B1 | 53.983756 | 8.145261 | 54.137367 | 8.174608 |
| B4 | 45.821464 | 5.932960 | 46.052239 | 6.005619 |
| B2 | 54.587168 | 8.650489 | 54.656608 | 8.655237 |
| B5 | 46.794230 | 6.647278 | 46.962517 | 6.709202 |
| B3 | running | running | running | running |

Table 4: |B4|-|B1| and |B5|-|B2| of the dE_N7 steps (derived; |step(B4)| - |step(B1)|)

| Pair | 6->8 | 8->10 |
|---|---|---|
| B4-B1 | 0.033852 | 0.043312 |
| B5-B2 | 0.041671 | 0.057176 |

Table 5: basis differences (derived)

| Diff | e | E(N7) | dE_N7 |
|---|---|---|---|
| B4-B1 | 6 | -8.003304 | 0.193548 |
| B4-B1 | 8 | -2.087165 | 0.159696 |
| B4-B1 | 10 | 0.081824 | 0.116384 |
| B5-B2 | 6 | -7.455584 | 0.292727 |
| B5-B2 | 8 | -1.707528 | 0.251056 |
| B5-B2 | 10 | 0.238507 | 0.193880 |
| B3-B5 | 6 | 1.792276 | -0.153666 |
| B3-B5 | 8 | 0.484246 | -0.147777 |
| B3-B5 | 10 | running | running |

Table 6: ratios T(B4)/T(B1) and T(B5)/T(B2) (derived)

| Ratio | I2 e6 | I2 e8 | N7 e6 | N7 e8 |
|---|---|---|---|---|
| T(B4)/T(B1) | 0.848801 | 0.728394 | 0.850655 | 0.734668 |
| T(B5)/T(B2) | 0.857239 | 0.768428 | 0.859229 | 0.775161 |

Step 4 checks (measured, from out.txt, flow_Rank0, args.txt of each run): all 28 finished runs have final ||eta|| between 8.2e-4 and 9.98e-4 (< 1e-3), 0 "Mass != Tr(rho)" lines, 0 "BCH_Transform not converged" lines, EHF -94.5768920. The e8 and e10 runs of each basis (I2 and N7) differ only in emax_imsrg, intfile, flowfile (and scratch for N7; I2 args have no scratch): PASS for all 10 pairs. Full printout: run `python3 -I T/tools/cycle26_ca10.py`.

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle26_ca10.py, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/ca_e10_cycle26.csv, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-26-A/RESULT.md.

Not done or not verified: B3 e10 (N7 run has no rc; I2 B3 e10 was not used because the pair is incomplete); T and ratios for B3.

Notes: The script requires both I2 and N7 rc 0 per (basis, e); the sign convention of "|B4|-|B1|" is |step(B4)| minus |step(B1)|.

Next: When B3 e10 N7 finishes, rerun the script to fill the B3 cells.
