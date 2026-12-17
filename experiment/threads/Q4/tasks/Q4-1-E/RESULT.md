Done: hwb0 (8 runs, 1 job) and hwnat (12 runs, 3 jobs) submitted and PENDING, 19 node-hours requested.

Task Q4-1-E. Done check: pass (nat.py jobs lists nat-Q4-hwb0-000 and nat-Q4-hwnat-000/001/002, all PENDING).

| What | Value | Kind | Source file |
|---|---|---|---|
| hwb0 runs | 8 (emax 6,8,10,12 at hw 12 and 20) | measured | experiment/threads/Q4/runsets/hwb0.txt |
| hwnat runs | 12 (eb14, es 6/8/10, B1 and B2, hw 12 and 20) | measured | experiment/threads/Q4/runsets/hwnat.txt |
| use_HF_reference_in_NAT=true lines | 6, all B2 | measured | hwnat.txt |
| 3N file size, hw12 and hw20 | 51715949000 bytes each | measured | /pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_..._hw{12,20}.0_ms18_36_24.stream.bin |
| hwb0 job | 63357871, 5.0 node-h | measured | nat.py jobs --thread Q4 |
| hwnat jobs | 63357875, 63357876, 63357877, 3.5 node-h each | measured | nat.py jobs --thread Q4 |
| Thread cpu node-hours after submit | 69.5 of 500 | measured | nat.py jobs --thread Q4 |

Jobs submitted: 63357871 (nat-Q4-hwb0-000), 63357875, 63357876, 63357877 (nat-Q4-hwnat-000..002).
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q4/lead/experiment/threads/Q4/tasks/Q4-1-E/RESULT.md. Run dirs: /pscratch/sd/h/heinzm/nat-study/runs/Q4/hwb0, /pscratch/sd/h/heinzm/nat-study/runs/Q4/hwnat.

Not done or not verified: hw= vs file-name hw agreement was checked by a quick script (no mismatch printed) and by reading the lines; the 2-body file sizes were not specified and not checked.

Notes: none.

Next: collect when jobs finish and extract with extract.py.
