# Task D1-4-C: Write and submit run set trival (validation of pert_triples_omega=bch) with build 0fb82ab

Do this now: `ls -l /pscratch/sd/h/heinzm/nat-study/builds/0fb82ab/libsci-zen3/imsrg++; head -3 /pscratch/sd/h/heinzm/nat-study/builds/0fb82ab/CHECK`.

Thread D1, cycle 4, task 3 of 3 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.34 CPU (cpu-8x16, 00:20:00).

L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`, N = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`, Q = `/pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-tri-b0`.
Background: `L/experiment/threads/D1/tasks/D1-3-F/RESULT.md` (the new parameter) and section 4 of `L/experiment/threads/D1/tasks/D1-3-C/RESULT.md` (the validation design).

## Steps

1. Write `L/experiment/threads/D1/tasks/D1-4-C/trival.runs` (format: one run per line, `<runname> <args...>`, like `L/experiment/threads/D1/tasks/D1-3-D/xform2.runs`). Base args = `Q/tri-O16-B0-e6/args.txt` (or `Q/tri-O16-B0-e8`, `Q/tri-Ca40-B0-e6` where named), with intfile/flowfile = run name, and only these additions:
   - `T_O16_e6_last`: nothing added (must reproduce Q3's printed triples).
   - `T_O16_e6_bch`: `pert_triples_omega=bch`
   - `T_O16_e6_bch_n005`: `pert_triples_omega=bch omega_norm_max=0.05`
   - `T_O16_e6_bch_ns`: `pert_triples_omega=bch omega_norm_max=50000`
   - `T_O16_e6_last_ns`: `omega_norm_max=50000`
   - `T_O16_e8_bch`, `T_O16_e8_bch_n005`: from tri-O16-B0-e8, as the e6 ones
   - `T_Ca40_e6_bch`: from tri-Ca40-B0-e6, `pert_triples_omega=bch`
2. Only if the CHECK of 0fb82ab starts with "exit 0": submit `N bundle --thread D1 --name trival --layout cpu-8x16 --build /pscratch/sd/h/heinzm/nat-study/builds/0fb82ab/libsci-zen3/imsrg++ --runs <file> --time 00:20:00`.
3. `N jobs --thread D1` and record the job id.

## Done when

`N jobs --thread D1` lists nat-D1-trival-000, or RESULT.md states that the build had not finished / failed its CHECK (quote `N jobs --thread D1 | grep 0fb82ab` and the CHECK head) and that trival.runs is written.

## Write

`L/experiment/threads/D1/tasks/D1-4-C/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`) and `trival.runs`. Nothing else.

## If something is off

- Binary missing or CHECK not "exit 0": write the runs file, do not submit, say so.
- Refused with "binary not found": retry once with the directory `.../builds/0fb82ab/libsci-zen3`; quote both lines if refused again.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
