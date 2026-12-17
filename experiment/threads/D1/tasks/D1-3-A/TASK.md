# Task D1-3-A: Fix the reading of NAT_density_emax (string map read as int), commit, and submit the build

Do this now: `git -C /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io log -1 --oneline` (must show a5f15448; your own checkout, edit code only there).

Thread D1, cycle 3, task 1 of 3. Time: about 15 minutes of your work. Node-hours: about 0.13 (build job). Do not compile here.

W = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io`
L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`
Cause (lead, measured): runs/D1/xform/X_B1_e8_s6/out.txt says `ERROR: transform matrix is 90x90, writer modelspace (emax 0) has 2 orbits`, also when `NAT_density_emax=8` is given (X_B1_e10_s6). `NAT_density_emax` is defined in `string_par` (W/src/Parameters.hh:121) but read with `parameters.i(...)` (W/src/imsrg++.cc:146), which looks in `int_par` and gets 0.

## Steps

1. In `W/src/Parameters.hh`, remove `{"NAT_density_emax", "-1"}` from `string_par` and add the same entry with the int value `-1` to `int_par` (map starting near line 154; follow the pattern of its other entries, keep the comment). Grep `W/src` for any other new NAT_ parameter that sits in one map but is read with the accessor of another (`parameters.s/.i/.d`), and fix it the same way if found; list each in RESULT.md.
2. Check that `W/src/HFMBPT.cc` ReadDensityMatrix still takes the first branch when density_emax is -1 (no other change expected).
3. `git -C W commit -am "NAT: NAT_density_emax is an int parameter (was read from the wrong map, gave 0)"`.
4. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py build --thread D1 --worktree W`.

## Done when

`git -C W log -1 --oneline` shows the new commit, `git -C W status --porcelain src` is empty, and `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread D1` lists `nat-D1-build-<newhash>`.

## Write

`L/experiment/threads/D1/tasks/D1-3-A/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`): commit hash, diff stat, build job id, binary path, any other mismatched parameter found. Code changes only in `W/src`.

## If something is off

- nat.py build refuses: copy the line into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
