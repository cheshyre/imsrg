# Task D1-1-F: Restore the cout format flags after the new FrozenNAT and HybridRemovedNorm printouts, commit, and submit the build

Do this now: `git -C /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io log -1 --oneline` (must show a5295f9; your own checkout, edit code only there).

Thread D1, cycle 1, task 6. Time: about 10 minutes of your work. Node-hours: about 0.13 (build job).

W = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io`
L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`

Why: commit a5295f9 writes `std::cout << std::scientific << std::setprecision(10)` in `W/src/HFMBPT.cc` (FrozenNAT line in DiagonalizeRho; HybridRemovedNorm lines in UseHFForHoleStates and UseHFForHoleAndValenceStates). These flags persist, so every later number printed by a hybrid run (`use_HF_reference_in_NAT=true`) changes format. Existing behavior must not change.

## Steps

1. In each of the three places (`git -C W show a5295f9 -- src/HFMBPT.cc` lists them), save the state before the first such print and restore it after the last one in that function: `std::ios_base::fmtflags f_old = std::cout.flags(); std::streamsize p_old = std::cout.precision();` … `std::cout.flags(f_old); std::cout.precision(p_old);`. Make sure the restore is reached on every path (no early return between save and restore).
2. Check nothing else in the diff of a5295f9 and e8c2cef (`git -C W diff e8c2cef~1 HEAD -- src`) sets persistent stream flags on `std::cout`; fix the same way if so.
3. `git -C W commit -am "NAT: restore cout format after new printouts"`, then `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py build --thread D1 --worktree W`.

## Done when

`git -C W log -1 --oneline` shows the new commit, `git -C W status --porcelain src` is empty, `nat.py jobs --thread D1` lists `nat-D1-build-<newhash>`, and `grep -n "std::scientific" W/src/HFMBPT.cc` shows each new use paired with a restore.

## Write

`L/experiment/threads/D1/tasks/D1-1-F/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`): hash, binary path, job id. Code changes only in `W/src`.

## If something is off

- nat.py build refuses: copy the line into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
