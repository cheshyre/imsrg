# Task Q3-29-C: Build the draft charter table of dE_N7 steps in e_small, one verdict line per case, from the existing data tables

Do this now: open /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/em_ns_cycle26.csv.

Thread Q3, cycle 29, task 3 of 3 in this cycle. Time: about 30 minutes of your work. Node-hours: 0.
T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3; write it out in full. Energies in MeV. dE_N7 = E(N7) - E(IMSRG(2)) at equal basis, e_small, three-body space (emax_3body_imsrg, e3max_imsrg) and Omega splitting scheme. Pairs: B4 against B1 and B5 against B2 (density basis against MP2 basis at equal e_big); B3 alone (no partner). Only finished runs (rc 0 / finished = yes) count; take the run directories from the source tables.

Rule (T/DECISIONS.md, cycle 18, cycle 28): D = |step(Bdens)| - |step(BMP2)|, step = dE_N7(e+2) - dE_N7(e). Per case (interaction, nucleus, space, step): if |D| < 0.01 MeV in every scheme present: "no difference"; if D < -0.01 in every scheme present: "faster"; if D > +0.01 in every scheme present: "not faster"; if D changes sign between the schemes and by more than 0.01 MeV: "not separable from the splitting". Write "default only" when the unsplit scheme is missing.

Sources (energies only from these files; do not read raw outputs): EM1.8/2.0 16O: T/data/em_ns_cycle26.csv (both schemes, (4,12), e4/6/8), T/data/step_612_e8_cycle26.csv ((6,12) e6/e8, (6,9)), T/data/eb14_cycle27.csv. NNLOsat 16O: T/data/nnlo_runs_cycle27.csv and nnlo_steps_cycle27.csv ((4,12) both schemes e4/6/8, (4,9)/(6,9)), T/data/o16_e10_cycle27.csv (e10), T/data/nnlo89_cycle28.csv, T/data/nnlo612_cycle28.csv. NNLOsat 40Ca: T/data/ca_cycle28.csv ((4,9) both schemes, (4,12) e6/e8), T/data/ca69_cycle28.csv ((6,9)), T/data/ca_e10_cycle27.csv (e10). If a source column is unclear, check it against the reading in T/findings/F-Q3-020.md, F-Q3-021.md, F-Q3-023.md and say which file you used.

## Steps

1. Write T/tools/charter_table.py (python3 -I) that reads these CSVs and writes T/data/charter_table.csv: one row per (interaction, nucleus, e_big, space, scheme, basis, step e->e+2) with dE_N7(e), dE_N7(e+2), step of dE_N7, step of E(IMSRG(2)), step of E(N7), run dirs.
2. Same script writes T/data/charter_verdicts.csv: one row per (interaction, nucleus, space, step, pair) with D per scheme and the verdict by the rule above.
3. Compare each verdict with the statement in the matching finding (F-Q3-020, F-Q3-021, F-Q3-023, ANSWER.md); list every mismatch with both numbers.
4. In RESULT.md: the verdict table (Markdown) and counts: how many cases faster / not faster / no difference / not separable / default only.

## Done when

`python3 -I T/tools/charter_table.py` runs without error and T/data/charter_verdicts.csv has one row per case; RESULT.md holds the table, the counts and the mismatch list.

## Write

T/tools/charter_table.py, T/data/charter_table.csv, T/data/charter_verdicts.csv, T/tasks/Q3-29-C/RESULT.md (form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md). Nothing else. Do not commit.

## If something is off

- A case has a value in a finding but not in any source CSV: list it as "missing in data" and leave it out of the counts.
- Anything unexpected: one line under "Notes" in RESULT.md. Do not investigate it.
