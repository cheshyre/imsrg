Done: NAT_frozen and the HybridRemovedNorm printout are implemented and committed as a5295f9c, and build job 63357655 (nat-D1-build-a5295f9) was submitted. It was PENDING when I checked, so the code is not compiled or tested yet.

Task D1-1-E. Done check: pass (git log shows a5295f9c, `git status --porcelain src` is empty, and nat.py jobs lists nat-D1-build-a5295f9).

| What | Value | Kind | Source |
|---|---|---|---|
| Commit | a5295f9c | measured | git -C W log -1 --oneline |
| Binary path (usable once CHECK shows reference values) | /pscratch/sd/h/heinzm/nat-study/builds/a5295f9/libsci-zen3/imsrg++ | measured | nat.py build output |
| Build job | 63357655, PENDING, 0.125 node-h | measured | nat.py jobs --thread D1 |
| Diff | 4 files, 66 insertions, 1 deletion (HFMBPT.cc 59, HFMBPT.hh 2, Parameters.hh 1, imsrg++.cc 5/1) | measured | git show --stat HEAD |

Jobs submitted: 63357655 nat-D1-build-a5295f9.
Files written: this file. Code is in /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io/src.

Not done or not verified: not compiled or run. The frozen path and the printouts are untested.

Notes: Hole detection uses `orbit.occ > 0`, which is the same set as `modelspace->holes`. The code exits with a message if the holes are not the first entries of orbvec. The hybrid removed-norm lines print only for orbits that are not replaced (occ <= 1e-8 in the hole variant, cvq >= 2 in the valence variant). NAT_frozen is also passed to the OccNat3Cut GetNaturalOrbitals call.

Next: Wait for the build CHECK file, then run a small frozen-NAT case and read the FrozenNAT and HybridRemovedNorm lines.
