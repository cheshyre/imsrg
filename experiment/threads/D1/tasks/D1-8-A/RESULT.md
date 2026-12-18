Done: 14 shared-qos test jobs submitted (2 xform3s, 9 msets, 3 crashFs), all pending at submission.

Task D1-8-A. Done check: pass (`nat.py jobs --thread D1` lists the 14 new jobs, all PENDING; nothing was run or read).

| Run | Job id | Set |
|---|---|---|
| X_B1_e10_s6 | 63426632 | xform3s |
| Y_B1_e10_s6 | 63426633 | xform3s |
| H_B1_e8_s6 | 63426634 | msets |
| D1_e8_s4 | 63426635 | msets |
| D1r_e8_s4 | 63426636 | msets |
| D1hr_e8_s4 | 63426637 | msets |
| S_nnlosat_B1_e8_s4 | 63426639 | msets |
| Y_B1_e10_s6 | 63426642 | msets |
| P_B1_e10_s6 | 63426643 | msets |
| T_B1_e10_s6 | 63426644 | msets |
| X_B1_e14_s6 | 63426646 | msets |
| F_em1820_o16_B0_e10 | 63426648 | crashFs |
| F_em1820_o16_B0_e12 | 63426649 | crashFs |
| F_em1820_o16_B2_eb14_es12 | 63426652 | crashFs |

Source of ids: `tasks/D1-8-A/submit.log` and `nat.py jobs --thread D1` (measured).
Jobs submitted: the 14 above. msets carry `--after 63410782`. Submitted from a shell with OMP_STACKSIZE=1G, so crashFs inherits it (route under test, per the card).
Files written: `tasks/D1-8-A/make.py`, `jobs.json`, `submit.log`, 14 scripts `<set>_<run>.sh`, run directories' parent dirs `/pscratch/sd/h/heinzm/nat-study/runs/D1/{xform3s,msets,crashFs}` (run dirs themselves are created by the scripts at start).
Not done or not verified: `bash -n` passed for all 14; all input files exist; the 43f9269 binary does not exist yet (expected). Nothing run, so gate untested. The generator replaces the old run dir path, intfile and flowfile only; crashF runs have no flowfile or scratch.

Notes: The first submit attempt failed on Python 3.6 (`capture_output`) before any job was sent; it was fixed and no duplicates exist.
Next: after the build job finishes, read gate.txt in each run dir; cancel originals only if the lead decides.
