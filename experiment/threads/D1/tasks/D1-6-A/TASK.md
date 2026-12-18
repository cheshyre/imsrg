# Task D1-6-A: Fix the empty orbit lookup in the density transform, build it, and queue its test xform3

Do this now: `cd /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io && git status --short && sed -n 45,152p src/HFMBPT.cc`.

Thread D1, cycle 6, task 1 of 2 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.125 (build) + 1.25 (one cpu node, 01:15:00).

S = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io` (code checkout, yours alone), L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`, C = `L/experiment/threads/D1/tasks/D1-6-A`, R = `/pscratch/sd/h/heinzm/nat-study/runs/D1`, N = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`.

Cause, already established (do not re-derive): `ReadDensityMatrix` does `ms_w_own = ( ... ModelSpace(...) )`. `ModelSpace::operator=` (both versions, src/ModelSpace.cc:1031 and 1085) does not copy `OrbitLookup`, so every `ms_w->GetOrbitIndex` returns NOT_AN_ORBIT, and the 8->10 run read 0 of 190 entries (R/xform2/X_B1_e10_s6/out.txt). It then stopped with rc 0, so it looked successful.

## Steps

1. In `S/src/HFMBPT.cc` only: replace the local `ModelSpace ms_w_own;` by `std::unique_ptr<ModelSpace> ms_w_own;` (add `#include <memory>`), fill it with `.reset(new ModelSpace(...))` in the two reference cases, and set `ms_w = ms_w_own.get();`. Do not change `ModelSpace::operator=` (existing behavior stays). At the end of the same function, only for `density_basis == "transform"`: if `nread == 0`, or `nskipped > 0`, or |trace - GetTargetMass()| > 1e-6, print a line starting `ERROR: NAT_density_basis=transform` with the three numbers and `exit(EXIT_FAILURE)`.
2. Read `git diff` once for syntax (you may not compile here), commit on the checkout's branch with a message ending in the line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`, then `N build --thread D1 --worktree S`. Note the job id and the binary path (BIN) it prints.
3. Write `C/xform3.sh` in the form of `R/xform2/job_000.sh` (same command form per run: cd, run.info, timeout, time -v, out.txt, rc; final `wait`), with `mkdir -p` of each run directory under `R/xform3`, args.txt written per run, 4 runs, 32 threads each, cores as in R/xform2/job_000.sh, `timeout 4380`, `export OMP_STACKSIZE=64M` at the top, binary BIN. Arguments are copied from the named args.txt; only the named changes, plus intfile/flowfile = the run name in the same form:
   - `H_B1_e8_s6`: R/ref-b12/B1_e8_s6/args.txt unchanged (no new parameter).
   - `X_B1_e10_s6`: R/xform2/X_B1_e10_s6/args.txt unchanged.
   - `Y_B1_e10_s6`: R/xform2/Y_B1_e8_s6/args.txt with `emax=10` and added `NAT_density_emax=8`.
   - `X_B1_e14_s6`: R/xform2/X_B1_e10_s6/args.txt with `emax=14` (NAT_density_emax stays 8).
4. `bash -n C/xform3.sh`, then `N submit --thread D1 --name xform3 --time 01:15:00 --after <build job id> --run-dir R/xform3 C/xform3.sh` (mkdir R/xform3 first). `submit` does not check for the binary, so it can be queued behind the build.

## Done when

`N jobs --thread D1` lists the build job and nat-D1-xform3, and `git -C S log -1 --stat` shows only src/HFMBPT.cc.

## Write

`C/RESULT.md`, in the form of `L/experiment/framework/templates/RESULT.md` (commit, build job, xform3 job, BIN, the diff). Nothing else outside C, S, R/xform3. Do not commit in L; the lead does.

## If something is off

- `submit` refuses: quote the refusal in RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
