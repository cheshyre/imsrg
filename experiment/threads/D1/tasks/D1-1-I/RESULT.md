Done: NAT_density_basis=transform implemented and committed as a1e4b710, build job 63361240 submitted (PENDING at last look; not compiled or run here, so the code is not verified).

Task D1-1-I. Done check: pass (git log -1 shows a1e4b710; `git status --porcelain src` empty; `nat.py jobs --thread D1` lists nat-D1-build-a1e4b71, PENDING).

| What | Value | Kind | Source file |
|---|---|---|---|
| commit | a1e4b710 | measured | git log in density-io checkout |
| binary path (when built) | /pscratch/sd/h/heinzm/nat-study/builds/a1e4b71/libsci-zen3/imsrg++ | measured (nat.py output) | nat.py build output |
| job | 63361240 nat-D1-build-a1e4b71, 0.125 node-h | measured | nat.py jobs |
| diff stat | 4 files, +85 -11 (HFMBPT.cc, HFMBPT.hh, Parameters.hh, imsrg++.cc) | measured | git diff --stat HEAD~1 |

Jobs submitted: 63361240 (nat-D1-build-a1e4b71).
Files written: this RESULT.md; code in /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io/src.

Not done or not verified: compile success and CHECK values of the build; the transform path is untested numerically.

Notes: Constructor used for a different writer emax: ModelSpace(emax, reference, valence) (or ModelSpace(emax, valence) if reference=="default"); reference and valence_space are passed from imsrg++.cc via extra defaulted arguments of SetDensityIO (not in the card's list). The same-emax case uses this run's modelspace and checks T is norbits x norbits. Orbits of the writer missing here are counted and skipped. No cout format was changed.

Next: check CHECK of build a1e4b71, then run a transform-read test against a density and C.mat from a writer run.
