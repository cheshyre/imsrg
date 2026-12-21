For NN-only O16 emax 4, the N7 B1-B2 offset at the last common s (42.437) is -0.023351 MeV (B2 not converged), which is 0.172 times the NN+3N N7 default B1-B2 offset (-0.135636 MeV).

Task Q3-25-A. Done check: pass (T/data/e4nn_cycle25.csv has the 12 runs plus offsets; B1-B2, s, both eta norms and the ratio are below).

| What | Value | Kind | Source file |
|---|---|---|---|
| N7 B1-B2 at last common s=42.43715 (B1 end) | -0.023351 MeV | derived (linear interp in s) | R/q3-e4nn/n7-O16satNN-B1e4-e4-t4-E12, n7-...-B2-... flow_Rank0 |
| ||eta|| at that s, B1 ; B2 | 9.807e-04 ; 1.003e-03 | measured | same flow files |
| Ratio to NN+3N N7 default B1-B2 (-0.135636) | 0.1722 | derived | T/data/e4test_cycle23.csv |
| N7 B1-B2 at s=4,8,12,16,20 | -0.0551, -0.0292, -0.0257, -0.0244, -0.0238 MeV | derived | same flow files |
| N7 B1-B2 change over last 2 units of s | +3e-06 MeV | derived | same |
| N7 B0-B2 at s=4,8,12,16,20, last common (37.42987) | -0.0529, -0.0138, -0.0088, -0.0039, -0.0003, +0.0042 MeV | derived | same; B0 eta 9.864e-04, B2 eta nearest 1.653e-03 at last s |
| N7 B0-B2 change over last 2 units | +0.000101 MeV | derived | same |
| N7 B3-B2 at s=4..20, last common (42.46952) | -2.85e-04, -9.9e-05, -6.7e-05, -4.5e-05, -2.9e-05, -5e-06 MeV; change last 2: 0.0 | derived | same; eta 1.001e-03 ; 1.003e-03 |
| E move from common s to end, B0 and B1 | 0.0 and 0.0 MeV (common s is the end of B0 and of B1) | derived | same |
| IMSRG(2) NN-only default B0-B2, B1-B2, B3-B2 | -0.015240, -0.188663, -0.000041 MeV | derived | R/q3-e4nn/i2-* Core Energy (rc 0) |
| IMSRG(2) NN-only none B0-B2, B1-B2, B3-B2 | -0.000026, -0.210754, -0.000014 MeV | derived | R/q3-e4nn/wns-i2-* Core Energy (rc 0) |
| dE_N7 = E(N7)-E(IMSRG2), default, B0 ; B1 | -0.481804 ; -0.336074 MeV | derived | n7-* and i2-* Core Energy, B0 and B1 (rc 0) |
| NN+3N default IMSRG2 B0-B2, B1-B2, B3-B2 | -0.233948, -0.058235, -0.000129 MeV | derived | T/data/e4test_cycle23.csv |
| NN+3N default N7 B0-B2, B1-B2, B3-B2 | -0.025037, -0.135636, -0.000012 MeV | derived | same |
| NN+3N none IMSRG2 B0-B2, B1-B2, B3-B2 | +0.002083, -0.063544, -0.000001 MeV | derived | same |
| NN+3N none N7 B0-B2, B1-B2, B3-B2 | -0.026202, -0.132550, -0.000011 MeV | derived | same |
| Run status | i2, wns-i2 (8) and n7 B0, B1 rc 0; n7 B2 and B3 rc 124, flow rows only (not converged), last s 42.470 and 42.470 | measured | rc files |

R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3. All 12 runs share EHF -113.3489321 (measured). Full per-run rows (E_core, s_last, eta) are in the CSV.

Jobs submitted: none.
Files written: T/tools/cycle25_e4nn.py, T/data/e4nn_cycle25.csv, T/tasks/Q3-25-A/RESULT.md.

Not done or not verified: no wns-n7 runs exist in q3-e4nn, so the "none" scheme has IMSRG(2) only. The N7 offsets involving B2 use a non-converged B2 flow.

Notes: The last common s equals the end of B1 (B1 ends at s=42.437, B2 flow at 42.470), so "E move to end" is 0 by construction for B1 and B0.

Next: Decide whether the N7 B2 and B3 runs need a rerun with a longer limit, since their offsets are flat to 1e-5 MeV over the last 2 units of s.
