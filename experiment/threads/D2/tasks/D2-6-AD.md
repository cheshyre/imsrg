# Task D2-6-AD: Add mode=proj to unit_test (cut storage vs projected full storage for the 7 N7 commutators), commit in agents/unittest, start the build

Do this now: `cd /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest && git log --oneline -2 && sed -n 1,120p src/unit_test.cc`.

Thread D2, cycle 6, task 2 of 4 in this cycle (runs after D2-6-AC). Time: about 30 minutes of your work. Node-hours: 0.125 (build).

Background: check 3 needs a reference for comm330ss and for lists with repeated-orbit kets, where the m-scheme reference is unusable (F-D2-007, lead checkout experiment/threads/D2/findings). The charter defines a cut as a projection: keep 3-body elements whose bra and ket triples are both kept. mode=proj tests exactly that, inside unit_test, for comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss. You are the only agent editing this checkout. HEAD must be the merge commit of D2-6-AC.

## Steps

1. Read src/unit_test.cc (kept_file/kept_random handling, how the cut ModelSpace and random operators are built) and enough of src/UnitTest.cc to reuse its RandomOp and the commutator calls of mode=ref. Write the design (5-10 lines) into RESULT.md before coding.
2. Implement mode=proj (only active when kept_file or kept_random is given; mode=ref and mode=mscheme unchanged): build the full ModelSpace (no list) and the cut ModelSpace (with the list) at the same emax/e3max/reference. For each requested commutator: random X, Y on the full space (same seed rule as mode=ref); project their 3-body parts (zero every element whose bra or ket orbit triple is not kept) -> Xp, Yp; Zf = commutator(Xp, Yp) on the full space, then project Zf's 3-body part. Copy Xp, Yp into operators on the cut space (0b, 1b, 2b identical; 3b element by element via orbit indices and J, e.g. GetME_pn/SetME_pn) -> Xc, Yc; Zc = commutator(Xc, Yc). Print per commutator one line `PROJ <name> d0=<|dZ0|> d1=<max|dZ1|> d2=<max|dZ2|> d3=<max|dZ3| over kept kets> norm3=<norm of projected Zf 3b> n3kept=<number of compared 3b elements> PASS|FAIL` with PASS if all d < 1e-10*(1+norm).
3. Compile check is NOT allowed here (no compiling on this node). Commit: "D2: unit_test mode=proj (cut storage vs projected full storage); other modes unchanged".
4. Start the build: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py build --thread D2 --worktree /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest`. Record job id and hash.
5. Write into RESULT.md a ready run script `runs/D2/unit-proj/run_unit.sh` (create the directory /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-proj and the script, in the style of runs/D2/unit-norep/run_unit.sh, binary path builds/<new hash>/libsci-zen3/unit_test), with these runs, all reference=He4 mode=proj: emax=1 e3max=3 kept_random=0.5 seed=1; emax=2 e3max=4 kept_random=0.5 seed=1; emax=2 e3max=6 kept_random=0.5 seed=2; emax=2 e3max=4 kept_file=runs/D2/unit-ketscan/<the repeated-orbit list used there, pick one>; emax=2 e3max=4 kept_random=1.0 seed=1 (all kept: must pass trivially); emax=2 e3max=4 kept_random=0.0 seed=1 (none kept). Do not submit it.

## Done when

`git log --oneline -1` in agents/unittest shows the commit, `nat.py jobs --thread D2` lists nat-D2-build-<hash>, and runs/D2/unit-proj/run_unit.sh exists.

## Write

`experiment/threads/D2/tasks/D2-6-AD/RESULT.md` in /pscratch/sd/h/heinzm/nat-study/threads/D2/lead, code in agents/unittest (src/unit_test.cc and, only if needed, src/UnitTest.cc/.hh), runs/D2/unit-proj/. Do not commit in the lead checkout. Do not change imsrg++ code paths.

## If something is off

- HEAD is not the D2-6-AC merge → stop and report.
- Two ModelSpace objects cannot coexist (shared static state found in the code) → write where in RESULT.md, implement the variant that builds the full-space result first, stores it as plain arrays keyed by (orbits, J), then builds the cut space; say so.
- nat.py refuses → copy its reason into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
