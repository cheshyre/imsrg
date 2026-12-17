Done: density write/read for natural orbitals is committed as e8c2cef (4 files, +82/-2) and build job 63357434 is submitted (PENDING at submit); not yet compiled or tested.

Task D1-1-C. Done check: pass (git log -1 shows e8c2cef, `git status --porcelain src` empty, `nat.py jobs --thread D1` lists nat-D1-build-e8c2cef).

| What | Value | Kind | Source file |
|---|---|---|---|
| Commit | e8c2cef (full e8c2cefa) on nat-experiment/D1.density-io | measured | git log in /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io |
| Binary path (usable after build and CHECK) | /pscratch/sd/h/heinzm/nat-study/builds/e8c2cef/libsci-zen3/imsrg++ | measured | nat.py build output |
| Build job | 63357434, nat-D1-build-e8c2cef, 0.125 node-h | measured | nat.py jobs --thread D1 |
| Diff stat | HFMBPT.cc 67, HFMBPT.hh 4, Parameters.hh 3, imsrg++.cc 10; +82/-2 | measured | git show --stat HEAD |

Jobs submitted: 63357434 (nat-D1-build-e8c2cef).
Files written: this RESULT.md; code in W/src (HFMBPT.cc, HFMBPT.hh, Parameters.hh, imsrg++.cc).

Not done or not verified: compile success, CHECK reference values, and the read/write round trip are not verified (build pending).

Notes: Added `#include "imsrg_util.hh"` and fstream/sstream to HFMBPT.cc. In imsrg++.cc the first GetNaturalOrbitals call (HF basis branch) was wrapped in braces to hold SetDensityIO. Comparing the size_t from GetOrbitIndex with the static int NOT_AN_ORBIT may give a sign-compare warning.

Next: when the build CHECK passes, run a write-then-read round trip (NAT_write_density=true, then NAT_density_file with NAT_density_basis=HF) and compare the NAT occupations.
