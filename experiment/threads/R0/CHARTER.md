# Charter R0: rehearsal thread (not part of the study)

This thread exists only to test the framework's mechanics. It is not listed in the study's configuration. Keep every step minimal; do no science.

## Cycle 1

1. Write one task card `tasks/R0-1-a.md` (template: `experiment/framework/templates/TASK.md`): "Run `nat.py jobs --thread R0` and `nat.py runs --thread R0`, and write their output into `tasks/R0-1-a/RESULT.md`."
2. Dispatch it to one `nat-worker` subagent.
3. Write `STATUS.md`, write `NEXT` with the line `jobs`, commit.

## Cycle 2 (when the header lists a finished job named `nat-R0-chk-000`)

1. Read `out.txt` of the two runs in the job's directory. Find the line `Core Energy = ...` in each.
2. Write `ANSWER.md`: first line `Core Energy <value> MeV in both runs.` (or what you found instead).
3. Write `NEXT` with the line `done`, commit.
