# Task D2-6-AC: Merge branch nat-experiment/D2.proj into nat-experiment/D2.unittest in agents/unittest (merge commit, no build)

Do this now: `cd /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest && git status --short && git log --oneline -1`.

Thread D2, cycle 6, task 1 of 4 in this cycle. Time: about 15 minutes of your work. Node-hours: 0.

Background: D2.unittest (628d4c09, unit_test with kept lists, modes ref/mscheme) and D2.proj (97a9ca8d: separate IMSRG model space 1ed0a9e, threebody_projection, KetMap fix, WriteBinary fix; build 97a9ca8 passed CHECK) share base 4ebff999. Task D2-6-AD will add a projection mode to unit_test on top of the merged branch. You are the only agent editing this checkout.

## Steps

1. Confirm the checkout is clean and HEAD is 628d4c09. If not, stop and report.
2. `git merge --no-ff nat-experiment/D2.proj -m "D2: merge D2.proj (projection mode, KetMap, WriteBinary fixes) into D2.unittest"`. No rebase, no reset, no force.
3. If conflicts: resolve keeping both sides' changes (unit_test/UnitTest changes from D2.unittest, everything else from D2.proj), then commit. List every conflicted file and how it was resolved in RESULT.md. If a conflict cannot be resolved by keeping both sides, `git merge --abort` and stop.
4. Record `git log --oneline -3` and `git diff --stat 628d4c09..HEAD` in RESULT.md.

## Done when

`git log --oneline -1` in agents/unittest shows the merge commit, and `git merge-base --is-ancestor 97a9ca8d HEAD && echo ok` prints ok.

## Write

`experiment/threads/D2/tasks/D2-6-AC/RESULT.md` in /pscratch/sd/h/heinzm/nat-study/threads/D2/lead (form of experiment/framework/templates/RESULT.md). Do not commit in the lead checkout. Do not start a build.

## If something is off

- Checkout not clean or HEAD differs → write it in RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
