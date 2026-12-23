# Task Q3-33-A: Read dE_N7 at e_small 10 for 40Ca NNLOsat (6,9) in B1/B2/B3/B5, the route misses from e6 and e8, and the step e8 -> e10

Do this now: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-ca69-e10` (expect 4 runs, rc 0).

Thread Q3, cycle 33, task 1 of 1 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.

T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3, R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full. Energies in MeV. All runs: 40Ca NNLOsat, e_big 10, default splitting of Omega. dE_N7 = last "Core Energy" of the N7 out.txt - last "Core Energy" of its IMSRG(2) partner's out.txt. Bases B1, B2, B3, B5 (B4 has no e10 run at (6,9)).

## Steps

1. Copy T/tools/cycle29_ca69.py to T/tools/cycle33_ca69e10.py and extend it: N7 at (6,9) e10 = R/q3-ca69-e10/n7-Ca40sat-B?x10-e10-t6-E9; IMSRG(2) partner = R/q3-nnlo-e10/i2-Ca40sat-B?x10-e10. Per run record rc, E, last flow s, eta, BCH warnings, "Mass != Tr(rho)" count, EHF (must be -94.5768920), and the number of "pushing back another Omega" lines. Keep the e6/e8 (6,9) rows of T/data/ca69_cycle29.csv unchanged (read them from the raw outputs again; state the largest change against the csv).
2. Run it with `python3 -I`; write T/data/ca69e10_cycle33.csv (one row per run, with run_dir).
3. Per basis at (6,9): dE_N7 at e6, e8, e10; steps e6->e8 and e8->e10; route misses M(e) = dE_N7(e) - dE_N7(10) for e = 6, 8 (equal to E(I2,e10)+dE_N7(e) - E(N7,e10)). Also E(N7, e10) per basis and the gain B5 - B2 and B3 - B1 in E(N7) at e10.
4. Charter case for the step e8 -> e10 at (6,9): D = |step(B5)| - |step(B2)| with the rule of T/DECISIONS.md, cycle 18 (|D| < 0.01 no difference; <= -0.01 faster; >= +0.01 not faster; one scheme only, so no separability test). Also the same D for B3 against B1 for information (not a charter pair).
5. Compare M(6), M(8) at (6,9) with the (4,9) values in T/data/ca_e10_cycle27.csv (or ANSWER.md: at most 0.231 from e6, 0.073 from e8) and with the director's D-003 (/pscratch/sd/h/heinzm/nat-study/threads/director/lead/experiment/director/findings/D-003.md): state whether the route from e8 at (6,9) misses by less than 0.1 MeV in every basis.

## Done when

T/data/ca69e10_cycle33.csv exists with 8 rows for e10 (4 N7, 4 IMSRG(2)) plus the e6/e8 rows, and T/tasks/Q3-33-A/RESULT.md gives a table per basis (dE_N7 e6/e8/e10, two steps, M(6), M(8)) and the D values of step 4 with their labels.

## Write

T/tools/cycle33_ca69e10.py, T/data/ca69e10_cycle33.csv, T/tasks/Q3-33-A/RESULT.md (form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md). Nothing else. Do not commit.

## If something is off

- A run with rc != 0 or no Core Energy: leave it out of the tables, list it with its last flow row.
- EHF differs or a "Mass != Tr(rho)" line: report in the first line of RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.
