Partly done: trival.runs (8 runs) is written, but no job was submitted because build 0fb82ab has not finished (its job is still PENDING).

Task D1-4-C. Done check: pass via the fallback (build not finished; both quoted below; trival.runs written).

| What | Value | Kind | Source file |
|---|---|---|---|
| binary libsci-zen3/imsrg++ and CHECK of 0fb82ab | absent (ls and head: No such file or directory) | measured | /pscratch/sd/h/heinzm/nat-study/builds/0fb82ab/ |
| build job | `63382684 nat-D1-build-0fb82ab PENDING 0.125 2026-12-17T21:21Z /pscratch/sd/h/heinzm/nat-study/builds/0fb82ab` | measured | `nat.py jobs --thread D1 \| grep 0fb82ab` |
| runs in trival.runs | 8, each with intfile/flowfile = run name | measured | trival.runs |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-4-C/trival.runs, RESULT.md.

Not done or not verified: submission of nat-D1-trival-000. The runs file was built from the Q3 args.txt with run-name substitution and was not test-run.

Notes: Resubmit the bundle (`--build .../builds/0fb82ab/libsci-zen3/imsrg++`, cpu-8x16, 00:20:00) once the CHECK starts with "exit 0".

Next: after the build job finishes and CHECK shows "exit 0", submit the trival bundle.
