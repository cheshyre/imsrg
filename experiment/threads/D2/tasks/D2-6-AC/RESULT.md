D2.proj was merged into D2.unittest in agents/unittest with no conflicts, giving merge commit d14fb7b9, and no build was started.

Task D2-6-AC. Done check: pass (`git log --oneline -1` shows d14fb7b9 "D2: merge D2.proj ..."; `git merge-base --is-ancestor 97a9ca8d HEAD` printed ok).

| What | Value | Kind | Source file |
|---|---|---|---|
| Checkout before merge | clean, HEAD 628d4c09 | measured | git status / git log in /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest |
| Conflicts | none (merge ort completed without conflict output) | measured | git merge output |
| git log -3 | d14fb7b9 merge; 97a9ca8d WriteBinary fix; dba03885 KetMap fix | measured | git log --oneline -3 |
| diff stat 628d4c09..HEAD | 45 files changed, 894 insertions, 41 deletions (src: Commutator.cc, IMSRGSolver.cc, ModelSpace.cc/.hh, Operator.cc/.hh, Parameters.hh, ThreeBodyChannel.cc, ThreeBodyME.cc/.hh, ThreeBodyStorage.hh, ThreeBodyStorage_pn.cc/.hh, imsrg++.cc; rest are experiment/threads/D2 records) | measured | git diff --stat |

Jobs submitted: none.
Files written: this file; merge commit d14fb7b9 in agents/unittest.

Not done or not verified: full diff --stat head was cut by tail (only last 20 lines recorded); no build or test of the merged tree.

Notes: none.

Next: run task D2-6-AD (projection mode in unit_test) on top of d14fb7b9.
