Partly done: data/chk2b-runs.txt written with 16 run lines (8 s/j pairs), but NOT submitted because /pscratch/sd/h/heinzm/nat-study/builds/dba0388/CHECK does not exist (directory contains only build.sh).

Task D2-5-AA. Done check: pass for the run list (16 non-comment lines, counted with grep); the submit branch is "build not ready" per the card, so no nat-D2-chk2b-000 expected.

| What | Value | Kind | Source file |
|---|---|---|---|
| run lines in chk2b-runs.txt | 16 | measured | data/chk2b-runs.txt |
| builds/dba0388/CHECK | absent (only build.sh listed) | measured | /pscratch/sd/h/heinzm/nat-study/builds/dba0388/ |

Jobs submitted: none.
Files written: experiment/threads/D2/data/chk2b-runs.txt, experiment/threads/D2/tasks/D2-5-AA/RESULT.md.

Not done or not verified: submission of bundle chk2b (build dba0388 not verified as passed); whether the new eps give ||Eta_3||>0 (not run).

Notes: run names are s-b-<name>/j-b-<name> (s-/j- prefix added to the card's b-* names, as in chk2).

Next: once builds/dba0388/CHECK exists and reports success, run the nat.py bundle command from step 3 of the card.
