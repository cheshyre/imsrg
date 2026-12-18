# Task D2-7-AF: Write and submit run set n7e4 (check 2 at emax 4, N7: storage cut vs projection reference) on build 97a9ca8

Do this now: `cat /pscratch/sd/h/heinzm/nat-study/runs/D2/ref-mn/mn-e4-n7-e3b4-E8/args.txt /pscratch/sd/h/heinzm/nat-study/runs/D2/ref-mn/mn-e4-n7-e3b4-E8/time.txt; head -6 /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/data/chk2b-runs.txt`.

Thread D2, cycle 7, task 1 of 2 in this cycle. Time: about 25 minutes of your work. Node-hours: about 1.5 (cpu-8x16, 01:30:00).

Background: check 2 compares a run with the storage-level cut (s-*, `threebody_cut=<cut> threebody_cut_eps=<eps>`) to a run on full storage in which every 3-body operator is projected after each step (j-*, same line plus `threebody_projection=true`). Up to now only emax 3 was tested (data/chk2.csv). This set repeats it at the production-like size emax=4 emax_3body_imsrg=4 e3max_imsrg=8 with IMSRG(3)-N7 (imsrg3_n7=true). Reference cost (measured, ref-mn/mn-e4-n7-e3b4-E8, present code, no cut): wall 2820 s.

## Steps

1. Write `/pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/data/n7e4-runs.txt` in the format of chk2b-runs.txt (comment line, then `name args`), with the same fixed args as chk2b plus `emax=4 emax_3body_imsrg=4 e3max_imsrg=8`. 8 runs = 4 s/j pairs: `e4-dE4`, `e4-dE6` (threebody_cut=dE, eps 4 and 6), `nat4-occnat1e-6` and `nat4-thesis1e-6` (basis=NAT, as in lowE3f-runs.txt l-nat3-* lines; cut names exactly as used in chk2b-runs.txt / lowE3f-runs.txt). Names: `s-n-<pair>` and `j-n-<pair>`.
2. Submit: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread D2 --name n7e4 --layout cpu-8x16 --build /pscratch/sd/h/heinzm/nat-study/builds/97a9ca8/libsci-zen3/imsrg++ --runs <that file> --time 01:30:00`. If `--build` needs another form, use the form the earlier sets used (see `python3 .../nat.py runs --thread D2 --name chk2b` run dirs' run.info, or DECISIONS.md lines about chk2b).
3. Record the job id.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread D2 --name n7e4` lists 8 runs, all pending or running, and `nat.py jobs --thread D2` shows the n7e4 job.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/tasks/D2-7-AF/RESULT.md` (form of experiment/framework/templates/RESULT.md) and data/n7e4-runs.txt. Nothing else. Do not commit.

## If something is off

- nat.py refuses (budget, layout, time) → write its message into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
