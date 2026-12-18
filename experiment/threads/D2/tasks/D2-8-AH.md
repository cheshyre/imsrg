# Task D2-8-AH: Make unit_test mode=proj show that its passes are nontrivial (output norms, negative control), commit, build, queue the runs

Do this now: `cd /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest && git log --oneline -1 && sed -n 80,215p src/unit_test.cc`.

Thread D2, cycle 8, task 1 of 3 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.16 (build 0.125, shared job 0.03).

Background: runs/D2/unit-proj passes everywhere, but the PROJ line prints only norm3. For comm330ss, 331, 231, 132, 232 the output is 0-, 1- or 2-body, so nothing shows that these outputs were nonzero. You are the only agent editing this checkout. HEAD must be 1d0d6f6.

## Steps

1. In mode=proj of src/unit_test.cc add `norm0=|Zf.ZeroBody| norm1=<Frobenius norm of Zf.OneBody> norm2=<sqrt of summed squares over Zf.TwoBody.MatEl>` to each PROJ line, right after `d3=...` and before `norm3=`. Make the tolerance per rank: d0 < 1e-10*(1+norm0), d1 with norm1, d2 with norm2, d3 with norm3. Append ` TRIVIAL` at the end of the line (after PASS|FAIL) when norm0, norm1, norm2 and norm3 are all 0.
2. Add option `neg=1` (default 0, mode=proj only): the full-space commutator uses UNprojected X, Y (keep copies of them before `project(X); project(Y)`), everything else unchanged; print `NEGATIVE CONTROL` on the SETUP part. Expected: FAIL for every commutator that takes a 3-body input, PASS for comm223ss (2-body inputs).
3. Update lead tools/parse_unit.py (/pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/tools/parse_unit.py) to read norm0, norm1, norm2 as extra columns at the end, still reading old logs: `python3 tools/parse_unit.py <runs/D2/unit-proj> 1d0d6f6` must reproduce data/unit-proj.csv in its existing columns.
4. Commit in agents/unittest ("D2: unit_test mode=proj prints output norms, negative control; other modes unchanged", ending with the line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`), then build: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py build --thread D2 --worktree /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest`. Do not edit the checkout after that.
5. Create /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-proj2/run_unit.sh in the style of runs/D2/unit-proj/run_unit.sh with the new binary: the 6 runs of unit-proj unchanged, plus p_e2E4_k50_neg (as p_e2E4_k50 with neg=1), p_e2E4_k50_s3 (kept_random=0.5 seed=3), p_e2E6_k20 (emax=2 e3max=6 kept_random=0.2 seed=4), and p_O16_e2E6_k50 (reference=O16 emax=2 e3max=6 kept_random=0.5 seed=5; the script's fixed reference=He4 must not override it). Submit it with `nat.py submit --thread D2 --name unit-proj2 --time 00:30:00 --qos shared --cpus 8 --after <build job> --run-dir <that directory> <script>` (see `nat.py submit --help`).

## Done when

`nat.py jobs --thread D2` lists nat-D2-build-<hash> and nat-D2-unit-proj2, and RESULT.md quotes the diff of the changed PROJ output code.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/tasks/D2-8-AH/RESULT.md` (form: experiment/framework/templates/RESULT.md), src/unit_test.cc, tools/parse_unit.py, runs/D2/unit-proj2/. Do not commit in the lead checkout. Do not compile here. Do not change imsrg++ code paths.

## If something is off

- nat.py refuses → copy its reason into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
