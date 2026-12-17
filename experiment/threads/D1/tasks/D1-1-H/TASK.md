# Task D1-1-H: Extract energies and checks from all finished D1 runs into data/ and tabulate the T5 differences

Do this now: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread D1`.

Thread D1, cycle 1, task 8. Time: about 25 minutes of your work. Node-hours: 0.

L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`
R = `/pscratch/sd/h/heinzm/nat-study/runs/D1` (run sets ref-b12, t5-write, t5-read, fno)

## Steps

1. Write `L/experiment/threads/D1/tools/extract.py` (standard library only, run with `python3 -I`). For every run directory under R that has `args.txt`, write one row to `L/experiment/threads/D1/data/runs.csv` with: set, run, dir, rc, wall_s (from time.txt), emax, emax_imsrg, flags (use_HF_reference_in_NAT, NAT_write_density, NAT_density_file basename, NAT_frozen), EHF (first `EHF =` line), e3Nat, the first `EMP2 =` line after `Truncating modelspace` is NOT wanted: take every `EMP2 = ` value in order as EMP2_1, EMP2_2, `E0_final` = third column of the last numeric line of the flow table before `Core Energy` (9 decimals), `Core Energy`, `Rp2_IMSRG`, `Rn2_IMSRG`, `R2_p1_IMSRG`, the `ReadDensityMatrix: read N entries ... skipped M` numbers and the `trace ... = T` value, `FrozenNAT: max ...` value, `HybridRemovedNorm: max=` value. Empty field when a line is absent. Runs without rc or with rc != 0: still a row, plus the last 5 lines of out.txt in `L/experiment/threads/D1/data/failures.txt`.
2. Run it: `python3 -I L/experiment/threads/D1/tools/extract.py`.
3. Write `L/experiment/threads/D1/data/t5.csv`: for each finished R_* run, the matching W_* run and the matching ref-b12 run (same B1/B2, same emax/emax_imsrg): columns case, E0_read, E0_write, E0_baseline, dE_read_write, dE_read_baseline, dE_write_baseline, and the same for Rp2_IMSRG. Same file `fno.csv`: B3 vs B2n vs B2 (ref-b12) vs B1 (ref-b12) at equal emax/emax_imsrg: EHF, e3Nat, E0_final, the FrozenNAT and HybridRemovedNorm values.

## Done when

`data/runs.csv` has one row per run directory listed by `nat.py runs --thread D1`, and `data/t5.csv` has one row per finished R_* run.

## Write

`L/experiment/threads/D1/tasks/D1-1-H/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`), with the t5.csv and fno.csv rows copied in as a table. Files only under `L/experiment/threads/D1/{tools,data,tasks/D1-1-H}`.

## If something is off

- A run still running: leave its fields empty, say so in RESULT.md.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
