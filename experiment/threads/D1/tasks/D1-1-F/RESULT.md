Done: cout flags are now saved and restored around all three new printouts, committed as e0f6d486, and build job 63357683 is submitted (PENDING, not yet run).

Task D1-1-F. Done check: pass (log shows new commit, `git status --porcelain src` empty, job nat-D1-build-e0f6d48 listed, each of 3 std::scientific groups paired with a restore).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| Commit | e0f6d486 | measured | git log in W |
| Binary path (after build) | /pscratch/sd/h/heinzm/nat-study/builds/e0f6d48/libsci-zen3/imsrg++ | measured (printed by nat.py) | nat.py build output |
| Job | 63357683 nat-D1-build-e0f6d48, PENDING, 0.125 node-h | measured | nat.py jobs --thread D1 |

Changes in W/src/HFMBPT.cc: save/restore in DiagonalizeRho (FrozenNAT print, inside the if block), UseHFForHoleStates and UseHFForHoleAndValenceStates (save before `removed_max` init, restore after the max print). No early return between save and restore (only error exit(0) paths elsewhere). The diff e8c2cef~1..HEAD in src adds no other scientific/fixed/setprecision/flags use.

Jobs submitted: 63357683 (nat-D1-build-e0f6d48).
Files written: this file; edit in /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io/src/HFMBPT.cc.

Not done or not verified: build completion and the CHECK file at /pscratch/sd/h/heinzm/nat-study/builds/e0f6d48/CHECK not verified; no compile done.

Notes: none.

Next: wait for the build and read builds/e0f6d48/CHECK before using the binary.
