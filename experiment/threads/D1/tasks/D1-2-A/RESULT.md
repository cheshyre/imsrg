Failed: nat.py bundle refused the submission (binary not found because build job 63361240 was still PENDING), so no xform job was submitted.

Task D1-2-A. Done check: fail (`nat.py runs --thread D1 --name xform` lists no runs; no `nat-D1-xform-000` job).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| State of build job 63361240 (nat-D1-build-a1e4b71) at submission | PENDING | measured | `nat.py jobs --thread D1` output |
| nat.py refusal | `REFUSED: binary not found for build '/pscratch/sd/h/heinzm/nat-study/builds/a1e4b71/libsci-zen3/imsrg++': /pscratch/sd/h/heinzm/nat-study/builds/a1e4b71/libsci-zen3/imsrg++` | measured | `nat.py bundle` output |
| runs written | 4 lines | measured | xform.runs |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-2-A/xform.runs, and this RESULT.md.

Not done or not verified: bundle submission; the CHECK file of build a1e4b71 was not read (build not complete). The density files in W8 exist (ls ok).

Notes: bundle with --after still requires the binary to exist at submission, so it cannot be queued behind the pending build. Not investigated further.

Next: Resubmit the same bundle command (without --after) once job 63361240 is COMPLETED and CHECK shows EHF = -104.7160805 and Core Energy = -142.649636.
