# Task D1-4-A: Submit run set xform2 (transform retest) with build 27b2492

Do this now: `cat /pscratch/sd/h/heinzm/nat-study/builds/27b2492/CHECK | head -5` (must show "exit 0").

Thread D1, cycle 4, task 1 of 3 in this cycle. Time: about 10 minutes of your work. Node-hours: 0.5 CPU (cpu-4x32, 00:30:00).

L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`, N = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`.

## Steps

1. Check the binary exists: `ls -l /pscratch/sd/h/heinzm/nat-study/builds/27b2492/libsci-zen3/imsrg++`.
2. Submit: `N bundle --thread D1 --name xform2 --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/builds/27b2492/libsci-zen3/imsrg++ --runs L/experiment/threads/D1/tasks/D1-3-D/xform2.runs --time 00:30:00`. Do not edit the runs file.
3. `N jobs --thread D1` and record the job id of xform2.

## Done when

`N jobs --thread D1` lists nat-D1-xform2-000 (or RESULT.md quotes the refusal line).

## Write

`L/experiment/threads/D1/tasks/D1-4-A/RESULT.md`, in the form of `L/experiment/framework/templates/RESULT.md`. Nothing else.

## If something is off

- Refused with "binary not found": retry once with `--build /pscratch/sd/h/heinzm/nat-study/builds/27b2492/libsci-zen3` (the directory); if refused again, quote both lines and stop.
- Refused for a layout or time rule: quote the line and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
