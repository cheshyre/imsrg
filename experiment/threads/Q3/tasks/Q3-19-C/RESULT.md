Done: the 24-run EM1.8/2.0 no-split control (omega_norm_max=50000) was submitted as job 63538603 (q3-em-ns, 28 h, PENDING at 13:10Z).

Task Q3-19-C. Done check: pass (nat.py jobs lists q3-em-ns; chain.list has 24 lines).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| Lines in run file | 24 (12 i2, 12 n7) | measured | /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-em-ns.runs |
| Script checks (7: count, ids, rc 0, no omega_norm_max, differences, N7 flags, density file) | all PASS | measured | output of tools/gen_em_ns.py |
| chain.list lines | 24 | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-em-ns/chain.list |
| Distinct wrappers | 1 (tools/imsrg_stack_d1.sh) | measured | gen_em_ns.py output |

Jobs submitted: 63538603 q3-em-ns.
Files written: T/tools/gen_em_ns.py, T/runsets/q3-em-ns.runs, /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-em-ns/, this file (T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3).

Not done or not verified: none.

Notes: Source runs had no exe.txt; the wrapper was read from the "Command being timed" line of time.txt (after taskset -c <cpus>).

Next: wait for the job; compare wns- results with the split-Omega sources at equal settings.
