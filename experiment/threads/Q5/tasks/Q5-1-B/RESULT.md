Done: cost_table.py runs and writes the three CSVs; 44 run directories in the nine Q1 sets give 44 density rows (all rc 0, compute_obdm=true); a looser eta_criterion (1e-2 or 1e-3 instead of 1e-6) would save only 1-7% (e_dens 8) and 0.8-4% (e_dens 12) of all scalar commutators, because the 190-504 density transformations dominate.

Task Q5-1-B. Done check: pass (script ran without error: "run dirs scanned: 44 density rows: 44 savings rows: 39 nat rows: 12").

EM1.8/2.0, HF basis (B0), all nuclei. Wall and node-hours from time.txt and layout (node-hours derived = wall x 1/slots; gpu-shared job = 1/4 node, 4x4 run = 1/16, 1x16 run = 1/4). Source: `data/density_costs.csv`.

| Nucleus | e_dens | Where | Layout | Wall s | Peak GiB | Transf. | N_ScalarComm | Comm last step | Magnus ops | Node-h |
|---|---|---|---|---|---|---|---|---|---|---|
| 16O | 8 | CPU (b0e8sb) | cpu-16x8 | 2620 | 8.2 | 190 | 6423 | 525 | 6 | 0.045 |
| 16O | 8 | GPU (d8gpu) | gpu-shared-4x4 | 1232 | 8.4 | 190 | 6423 | 525 | 6 | 0.021 |
| 40Ca | 8 | CPU (b0e8sb) | cpu-16x8 | 4651 | 8.2 | 190 | 10806 | 463 | 11 | 0.081 |
| 40Ca | 8 | GPU (d8gpu) | gpu-shared-4x4 | 1901 | 8.4 | 190 | 10806 | 463 | 11 | 0.033 |
| 48Ca | 8 | CPU (b0e8sb) | cpu-16x8 | 5715 | 8.2 | 190 | 11324 | 415 | 12 | 0.099 |
| 48Ca | 8 | GPU (d8gpu) | gpu-shared-4x4 | 1945 | 8.4 | 190 | 11324 | 415 | 12 | 0.034 |
| 16O | 10 | CPU (d10) | cpu-8x16 | 17005 | 27.9 | 322 | 10111 | 514 | 6 | 0.590 |
| 16O | 10 | GPU (hard10gpu) | gpu-shared-1x16 | 4850 | 28.0 | 322 | 10111 | 514 | 6 | 0.337 |
| 40Ca | 10 | CPU (d10) | cpu-8x16 | 30795 | 27.8 | 322 | 17412 | 439 | 11 | 1.069 |
| 40Ca | 10 | GPU | none (EM1820 Ca40 e10 not run on GPU) | | | | | | | |
| 48Ca | 10 | CPU (d10) | cpu-8x16 | 32795 | 27.9 | 322 | 18083 | 411 | 12 | 1.139 |
| 48Ca | 10 | GPU | none | | | | | | | |
| 16O | 12 | CPU (d12) | cpu-2x64 | 65690 | 57.2 | 504 | 14983 | 514 | 6 | 9.124 |
| 40Ca | 12 | CPU (d12) | cpu-2x64 | 122649 | 57.3 | 504 | 26052 | 396 | 11 | 17.035 |
| 48Ca | 12 | none | | | | | | | | |

All values measured (wall, memory, counters) except node-hours (derived). Layout slot share used for b0e8sb (11 runs on 16 slots) and d10 (6 on 8 slots) is 1/16 and 1/8, derived. The 16O e_dens 6 check run (gpuchk) is in the CSV, not in this table.

Looser eta_criterion (derived estimate, `data/eta_savings.csv`; keeps commutators per transformation fixed; share = (last - here)/N_ScalarCommutators; dE = E0 at that step minus final E0):

| Nucleus | e_dens | eta < | step | Comm so far | Magnus ops | dE keV | Share saved |
|---|---|---|---|---|---|---|---|
| 16O | 8 | 1e-2 | 19 | 100 | 6 | 3.315 | 0.066 |
| 16O | 8 | 1e-3 | 32 | 165 | 6 | 0.045 | 0.056 |
| 16O | 8 | 1e-6 | 104 | 525 | 6 | 0 | 0 |
| 40Ca | 8 | 1e-2 | 29 | 137 | 11 | 1.782 | 0.030 |
| 40Ca | 8 | 1e-3 | 43 | 203 | 11 | 0.016 | 0.024 |
| 48Ca | 8 | 1e-2 | 29 | 140 | 12 | 1.317 | 0.024 |
| 48Ca | 8 | 1e-3 | 42 | 191 | 12 | 0.017 | 0.020 |
| 16O | 10 | 1e-2 / 1e-3 | 19 / 31 | 94 / 154 | 6 | 3.224 / 0.049 | 0.042 / 0.036 |
| 40Ca | 10 | 1e-2 / 1e-3 | 29 / 42 | 136 / 188 | 11 | 1.826 / 0.021 | 0.017 / 0.014 |
| 48Ca | 10 | 1e-2 / 1e-3 | 29 / 42 | 139 / 191 | 12 | 1.434 / 0.016 | 0.015 / 0.012 |
| 16O | 12 | 1e-2 / 1e-3 | 19 / 31 | 94 / 154 | 6 | 3.187 / 0.046 | 0.028 / 0.024 |
| 40Ca | 12 | 1e-2 / 1e-3 | 29 / 42 | 136 / 188 | 11 | 1.811 / 0.020 | 0.010 / 0.008 |

The 1e-6 rows (full flow) save 0 at every e_dens, as expected (code default eta_criterion = 1e-6). Rows for 48Ca at e_dens 12 do not exist (no run). Same flow steps at e_dens 8 and 10 (first-row eta thresholds are nearly equal), so the saving falls with e_dens because the density cost grows.

Magnus operator count (step 3): the drop rule (1 + rows where sqrt(c6^2+c7^2) falls by >0.1%) equals the code rule (1 + rows with ||Omega|| > omega_norm_max = 0.25, split at the start of the next step; src/Parameters.hh line 129, src/IMSRGSolver.cc lines 265 and 350) in all 44 runs, so the count is right; e.g. 16O e8 gives 6, 40Ca e8 gives 11, 48Ca e8 gives 12. (Code-rule check done on the flow files, not by reading counter N_Operators, which is 11 in 16O out.txt and counts all operators.)

h1nat natural-orbital runs (`data/nat_costs.csv`; e_big 14, layout cpu-4x32, 12 runs, all rc 0, peak memory 76.8-76.9 GiB in every run). Mean node-hours over B1 and B2 (derived, share 1/4):

| Nucleus | e_small 6 | e_small 8 | e_small 10 |
|---|---|---|---|
| 16O | 0.229 (wall 3317 / 3283 s) | 0.240 (3461 / 3441 s) | 0.295 (4208 / 4291 s) |
| 40Ca | 0.280 (4105 / 3964 s) | 0.292 (4286 / 4109 s) | 0.359 (5200 / 5146 s) |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q5/lead/experiment/threads/Q5/tools/cost_table.py, data/density_costs.csv, data/eta_savings.csv, data/nat_costs.csv (same directory), this RESULT.md.

Not done or not verified: E0 stability beyond the eta thresholds for NAT-basis runs (savings table covers HF-basis EM1.8/2.0 only, per card); peak memory is max RSS in GiB (kB/1048576), not GB.

Notes: (1) The density_costs.csv includes 8 NAT-basis runs (d8cpu, d10) and the other interactions, in addition to the EM1820 HF rows. (2) The savings are small because N_ScalarCommutators includes the density transformations; a looser eta_criterion changes the flow, and the estimate assumes the same commutators per transformation. (3) The h1nat peak RSS of 76.8 GiB equals across all runs; not followed up.

Next: decide whether to apply a single eta threshold of 1e-3 in density runs only if the 16O/Ca dE of 0.02-0.05 keV is acceptable; the estimated cost saving at e_dens 10-12 is at most 4%, so it is not worth a change.
