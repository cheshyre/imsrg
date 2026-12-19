Done: generator, 14 GPU density run dirs, 36 CPU run dirs and the three scripts are written; nothing submitted.

Task Q5-1-A. Done check: pass (bash -n ok for 3 scripts; 14 cheapd dirs; 36 cheapb dirs; word-set comparison of 50 args.txt against their sources showed only intended differences, 0 bad; all NAT_density_transform files exist and every cheapb density dir exists).

| What | Value | Kind | Source file |
|---|---|---|---|
| cheapd run dirs (8 at e8, 6 at e10) | 14 | measured (ls) | /pscratch/sd/h/heinzm/nat-study/runs/Q5/cheapd/ |
| cheapb run dirs (eta2+eta3: 32, w1: 4) | 36 | measured (ls) | /pscratch/sd/h/heinzm/nat-study/runs/Q5/cheapb/ |
| args.txt with unintended differences | 0 of 50 | measured (Python word sets) | tools/gen_cheap.py outputs vs Q1 d8gpu/d10 and Q2 p14o/p14ca args.txt |
| rc files present in new dirs | none | measured | runs/Q5/cheap* |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q5/lead/experiment/threads/Q5/tools/gen_cheap.py; /pscratch/sd/h/heinzm/nat-study/runs/Q5/cheapd/{all.sh,all.inner.sh}; /pscratch/sd/h/heinzm/nat-study/runs/Q5/cheapb/all.sh; the 50 run dirs with args.txt.

Not done or not verified: scripts were only syntax-checked, not run. Per-run time limits are as the card says (e8 2h, e10 4h); nat.py's budget rules were not tested since submit is not part of this task.

Notes: cheapd runs are written as a subshell per run with the rc-0 skip inline; the cheapb all.sh is p14o/a.sh with its path and run list replaced (es 8 before es 6; eta2, eta3, w1 inside).

Next: submit cheapd/all.sh as a GPU job via nat.py submit, then cheapb/all.sh with an afterok dependency.
