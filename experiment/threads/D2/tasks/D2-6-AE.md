# Task D2-6-AE: Move the D2 product draft (USAGE.md, BUILD.draft) from build 654e758 to build 97a9ca8

Do this now: `cat /pscratch/sd/h/heinzm/nat-study/products/D2/USAGE.md /pscratch/sd/h/heinzm/nat-study/products/D2/BUILD.draft && cd /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/proj && git log --oneline -4`.

Thread D2, cycle 6, task 3 of 4 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.

Background: build 97a9ca8 (agents/proj, commit 97a9ca8d) = 654e758 + KetMap fix (dba03885: kept lists at e3max_imsrg < 3*emax_3body_imsrg no longer throw out_of_range in comm331ss) + WriteBinary fix (97a9ca8d: Omega scratch round trip writes all bytes; F-D2-009 in the lead checkout experiment/threads/D2/findings). CHECK passed: /pscratch/sd/h/heinzm/nat-study/builds/97a9ca8/CHECK. The product stays a DRAFT: checks 2, 3 are not complete.

## Steps

1. In products/D2/BUILD.draft: binary path -> /pscratch/sd/h/heinzm/nat-study/builds/97a9ca8/libsci-zen3/imsrg++, keep "DRAFT, checks not complete".
2. In products/D2/USAGE.md: commit 654e7585 -> 97a9ca8d and binary path -> 97a9ca8. Re-verify every file:line in the parameter table against agents/proj at 97a9ca8d (`git -C ... show 97a9ca8d:src/<file> | grep -n ...`) and correct the ones that moved.
3. Add a short section "Fixes in this build" with the two fixes above (commit hashes, files), and one line: "IMSRG(3) observables other than the energy (operators transformed from the scratch Omega pieces) from builds without 97a9ca8d's WriteBinary fix are suspect (F-D2-009); effect size measured by D2 run set fix9 (pending)."
4. Add a section "Status of the checks" that says: see experiment/threads/D2/ANSWER.md on branch nat-experiment/D2 (do not copy numbers).

## Done when

`grep -c 654e758 /pscratch/sd/h/heinzm/nat-study/products/D2/USAGE.md /pscratch/sd/h/heinzm/nat-study/products/D2/BUILD.draft` gives 0 for both, and every file:line in the table was checked (list them in RESULT.md with ok/moved).

## Write

`experiment/threads/D2/tasks/D2-6-AE/RESULT.md` in /pscratch/sd/h/heinzm/nat-study/threads/D2/lead, and the two files in /pscratch/sd/h/heinzm/nat-study/products/D2/. Nothing else. Do not edit code, do not commit.

## If something is off

- A table line cannot be located at 97a9ca8d → mark it "not found" in USAGE.md and RESULT.md.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
