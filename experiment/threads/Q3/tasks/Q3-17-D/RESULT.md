Failed: the step 1 counter check failed for B4x10 at (6,12,1e-8) (got 147264844, card requires 147209230), so nothing was bisected or submitted.

Task Q3-17-D. Done check: fail (no q3-cut3-s or q3-cut3-l job submitted, per the card rule "a check of step 1 fails -> submit nothing").

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| cutcount B4x8 (4,12,1e-7) elements | 13383491 (expected 13383491, pass) | derived | /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-cut1/c1e-7-n7-O16-B4x8-e6-t4-E12/out.txt |
| cutcount B4x10 (6,12,1e-8) elements | 147264844 (expected 147209230, FAIL, +55614 = +0.038%) | derived | /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l3p5-m/n7-O16-B4x10-e6-t6-E12/out.txt |

Jobs submitted: none.
Files written: this file only.

Not done or not verified: steps 2-4 (bisection, run files, csv, submission) not run.

Notes: the second count differs slightly from the card's value (possibly the counter or the out.txt occupation table changed); not investigated.

Next: lead checks which value is right for the L3p5-m reference count (and why cutcount gives 147264844), then reissue the card.
