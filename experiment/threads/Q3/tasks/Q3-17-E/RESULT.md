Done: submitted q3-cut3-s (job 63533319, 4 runs, 2 h) and q3-cut3-l (job 63533322, 4 runs, 15 h) with eps matched to within 0.2% of the target element counts.

Task Q3-17-E. Done check: pass (`nat.py jobs --thread Q3` lists both jobs, PENDING, one job each with 4 runs).

| What | Value | Kind | Source file |
|---|---|---|---|
| Counter check B4x8 (4,12) eps 1e-7 | 13383491 (required 13383491) | measured | R/q3-cut1/c1e-7-n7-O16-B4x8-e6-t4-E12/out.txt |
| Counter check B4x10 (6,12) eps 1e-8 | 147264844 vs storage 147209230 (0.04%) | measured | R/q3-l3p5-m/n7-O16-B4x10-e6-t6-E12/out.txt |
| B4x8 and B5x8, target 8885687 | eps 1.99e-7, 8892542, +0.08% | derived | T/data/cut_match_cycle17.csv |
| B4x8 and B5x8, target 23233564 | eps 2.07e-8, 23186653, -0.20% | derived | same |
| B4x10 and B5x10, target 17530526 | eps 2.15e-7, 17541377, +0.06% | derived | same |
| B4x10 and B5x10, target 100530270 | eps 2.00e-8, 100729657, +0.20% | derived | same |

Jobs submitted: 63533319 nat-Q3-q3-cut3-s-000 (cpu-4x32, 2 h), 63533322 nat-Q3-q3-cut3-l-000 (cpu-4x32, 15 h); run dirs R/q3-cut3-s, R/q3-cut3-l.
Files written: T/data/cut_match_cycle17.csv, T/runsets/q3-cut3-s.runs, T/runsets/q3-cut3-l.runs, this file. Scratch script /tmp/q317e/bis.py (not part of the record).

Not done or not verified: B5 tables were not compared count by count; B5 gave identical best eps and counts to B4 in all four targets, so the same eps was used. Each target used 12 bisection counts on a 3-significant-digit grid (1e-10 to 1e-4); the final count is one of the bisection points. New-vs-source line diff checked: only id and eps differ (wrapper column removed in the -l file as instructed).

Notes: none.

Next: when both jobs finish, compare cm1/cm2 energies with the c1e-7/c1e-8 runs at equal element counts.
