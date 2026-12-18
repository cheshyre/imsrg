Done: the orbit-lookup fix is committed (916139d7, only src/HFMBPT.cc) and built by job 63406292, and xform3 (4 runs) is queued as job 63406309 after it; neither has run yet, so the fix is not verified.

Task D1-6-A. Done check: pass (`nat.py jobs --thread D1` lists nat-D1-build-916139d 63406292 and nat-D1-xform3 63406309, both PENDING; `git log -1 --stat` shows only src/HFMBPT.cc, 13 insertions, 3 deletions).

| What | Value | Kind | Source file |
|---|---|---|---|
| Commit | 916139d7 | measured | git log in S |
| Build job | 63406292 | measured | nat.py build output |
| xform3 job | 63406309 (01:15:00, 1.25 node-h) | measured | nat.py submit output, nat.py jobs |
| BIN | /pscratch/sd/h/heinzm/nat-study/builds/916139d/libsci-zen3/imsrg++ | measured | nat.py build output |
| Runs | H_B1_e8_s6; X_B1_e10_s6; Y_B1_e10_s6 (emax=10, NAT_density_emax=8); X_B1_e14_s6 (emax=14) | derived from the named args.txt | C/xform3.sh |

Diff (S/src/HFMBPT.cc): added `#include <memory>`; `ModelSpace ms_w_own;` became `std::unique_ptr<ModelSpace> ms_w_own;`; the two reference cases use `ms_w_own.reset(new ModelSpace(...))` and `ms_w = ms_w_own.get();`. At the end of the function, for transform only: if nread == 0 or nskipped > 0 or |tr - GetTargetMass()| > 1e-6, print `ERROR: NAT_density_basis=transform nread=.. nskipped=.. trace=.. (target mass ..)` and `exit(EXIT_FAILURE)`. ModelSpace::operator= is unchanged.

Jobs submitted: build 63406292 (nat-D1-build-916139d), xform3 63406309 (nat-D1-xform3, --after 63406292).
Files written: C/xform3.sh, C/RESULT.md, directory R/xform3 (empty until the job starts; the script makes the run directories), commit 916139d7 in S.

Not done or not verified: the code was not compiled here; the build result and the CHECK file of the build are not read yet; xform3 has not run.

Notes: the job list also shows nat-D1-crashE 63406296 PENDING, which I did not submit. In the script, `args.txt` is written per run with `echo` at the top, before the runs start. H_B1_e8_s6 args are ref-b12/B1_e8_s6 with only intfile/flowfile renamed.

Next: after the build finishes, check builds/916139d/CHECK, then read the "ReadDensityMatrix: read" lines in R/xform3/*/out.txt.
