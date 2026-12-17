Done: bundle ref-mn submitted as job 63357381 (nat-D2-ref-mn-000, PENDING) with 16 runs, 1.5 cpu node-hours.

Task D2-1-D. Done check: pass (jobs lists one job nat-D2-ref-mn-000, PENDING; runs lists 16 run directories, all pending).

| What | Value | Kind | Source file |
|---|---|---|---|
| runs in runs.txt (non-comment lines) | 16 | measured | tasks/D2-1-D/runs.txt |
| job | 63357381 nat-D2-ref-mn-000 PENDING, 1.5 node_hours, submitted 2026-12-17T12:42Z | measured | nat.py jobs --thread D2 |
| thread D2 cpu node-hours | 1.5 of 100 | measured | nat.py jobs --thread D2 |
| run dirs listed | 16 (mn-e2-im2, mn-e2-n7, mn-e2-n7-e3b1-E3, mn-e3-im2, mn-e3-n7, mn-e3-n7-dE2, mn-e3-n7-dE4, mn-e3-n7-e3b2-E6, mn-e4-im2, mn-e4-n7-e3b2-E6, mn-e4-n7-e3b4-E8, mn-nat3-im2, mn-nat3-n7, mn-nat3-n7-occ1, mn-nat3-n7-occ1e-4, mn-nat3-n7-occ1e-6), all pending | measured | nat.py runs --thread D2 --name ref-mn |
| OMP_NUM_THREADS=8 lines in job_000.sh | 16 of 16 | measured | /pscratch/sd/h/heinzm/nat-study/runs/D2/ref-mn/job_000.sh |
| lines with scratch= | 12 (each a per-run path <run_dir>/scr) | measured | same |

Jobs submitted: 63357381 (nat-D2-ref-mn-000).
Files written: this RESULT.md; run directories and job_000.sh under /pscratch/sd/h/heinzm/nat-study/runs/D2/ref-mn.

Not done or not verified: scratch= appears in only 12 of 16 run lines; I did not check the other 4 (presumably the -im2 runs, which have no scratch= in runs.txt).

Notes: none beyond the above.

Next: wait for job 63357381, then collect rc, wall_s and energies from the 16 run directories.
