Done: q3-tri-b0 (1 job) and q3-tri-nat (4 jobs) were submitted, 5 jobs pending, 24 run directories with args.txt.

Task Q3-1-A. Done check: pass (nat.py jobs lists 63357420 and 63357422/24/25/27 as PENDING; 24 args.txt found under runs/Q3/q3-tri-*/).

| What | Value | Kind | Source file |
|---|---|---|---|
| run lines q3-tri-b0 / q3-tri-nat | 8 / 16 | measured | runsets/q3-tri-b0.runs, q3-tri-nat.runs |
| lines with perturbative_triples=true, eta_criterion=1e-3, ds_0=0.01 | all (8/8, 16/16; each token counted separately) | measured | same |
| ME files (2bme, 3bme) | both exist | measured | ls -l, /pscratch/sd/h/heinzm/MEs/1820_EM_magic/ |
| imsrg_stack.sh | executable (-rwxrwx---) | measured | tools/imsrg_stack.sh |
| job q3-tri-b0-000 | 63357420, PENDING, 3.0 node-h | measured | nat.py jobs --thread Q3 |
| jobs q3-tri-nat-000..003 | 63357422, 63357424, 63357425, 63357427, PENDING, 3.0 node-h each | measured | nat.py jobs --thread Q3 |
| node-hours of this task | 15 | derived (3 + 4x3) | nat.py jobs |
| args.txt count | 24 | measured | ls runs/Q3/q3-tri-*/*/args.txt |

Jobs submitted: 63357420 (q3-tri-b0-000), 63357422, 63357424, 63357425, 63357427 (q3-tri-nat-000..003).
Files written: this RESULT.md. Run directories /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-tri-b0 and q3-tri-nat were created by nat.py.

Not done or not verified: no run has started; outputs not checked.

Notes: The card's grep for the three tokens as one adjacent string cannot match (tokens are not adjacent in the lines); I checked each token separately instead.

Next: Wait for the jobs, then extract the triples energies.
