# Task D2-7-AG: Extend tools/classify_unit.py (or write tools/parse_unit.py) to turn unit_test logs of all three modes (mscheme, ref, proj) into one CSV

Do this now: `cd /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest && git show 1d0d6f6d --stat && git show 1d0d6f6d:src/unit_test.cc | grep -n "cout\|printf" | head -80`.

Thread D2, cycle 7, task 2 of 2 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.

Background: two unit_test jobs on build 1d0d6f6 will finish soon: unit-proj (runs/D2/unit-proj, mode=proj, 6 runs) and unit-norep2 (runs/D2/unit-norep2, mode=mscheme and ref, 8 runs). Logs are up to 200 MB; the per-commutator verdict lines start with `TEST <comm> PASS|FAIL`, and m-scheme sums are on lines `Mscheme_Test_<comm>  sum_m, sum_J = a b    summed error = e  => PASS|FAIL`. The existing CSV format is data/unit-ketscan.csv (run_dir,run,list,n_triples,build,mode,comm,sum_m,sum_J,err,result,rc). The lead wants a script that produces that format for any run dir, with mode=proj's own difference numbers (whatever unit_test.cc prints in proj mode, e.g. max |diff| and norms) in the sum_m/sum_J/err columns or extra columns.

## Steps

1. From src/unit_test.cc at 1d0d6f6d, list every line printed per commutator in each mode (proj, mscheme, ref) and what it means. Write this list into RESULT.md.
2. Write `/pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/tools/parse_unit.py <run_dir> <build> > out.csv`: one row per (log, commutator); reads only `grep -a`-style matching lines (stream the file, do not load 200 MB into memory); takes list and n_triples from the run script / list file if present, else blank; rc from the last `rc=` line.
3. Test it on runs/D2/unit-ketscan (build 628d4c0): the output must equal data/unit-ketscan.csv in the columns run,comm,sum_m,sum_J,err,result,rc (`diff` after `cut`). If unit-proj or unit-norep2 logs already exist with an `rc=` line, run it on them too and save data/unit-proj.csv / data/unit-norep2.csv.

## Done when

`python3 tools/parse_unit.py /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-ketscan 628d4c0` reproduces data/unit-ketscan.csv in those columns (diff empty), reported in RESULT.md.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/tasks/D2-7-AG/RESULT.md`, tools/parse_unit.py, and (only if the logs are complete) data/unit-proj.csv, data/unit-norep2.csv. Nothing else. Do not commit. Do not edit code under agents/.

## If something is off

- proj mode prints nothing per commutator that can be parsed → say so in RESULT.md, quote the lines, and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
