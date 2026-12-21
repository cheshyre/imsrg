Done: job 63586990 (nat-Q3-q3-nnlo-e10, 16:00:00, 1 node) submitted with 20 NNLOsat runs at emax_imsrg=10 (40Ca and 16O, five bases each; i2 and N7).

Task Q3-23-E. Done check: pass (nat.py jobs lists q3-nnlo-e10 as PENDING; chain.list has 20 lines).

| What | Value | Kind | Source file |
|---|---|---|---|
| Script checks (20 lines, distinct new ids, emax=10 and emax_imsrg=10, A/reference, no omega_norm_max, diff only id+emax_imsrg, paths) | all PASS | measured | T/tools/gen_nnlo_e10.py (run output) |
| Job | 63586990 PENDING | measured | nat.py jobs --thread Q3 |
| chain.list lines | 20 | measured | R/q3-nnlo-e10/chain.list |
| OMP_STACKSIZE=1G | set in wrapper imsrg_stack_d1c.sh line 3; not in chain.sh | measured | T/tools/imsrg_stack_d1c.sh, R/q3-nnlo-e10/chain.sh |

Jobs submitted: 63586990 q3-nnlo-e10.
Files written: T/tools/gen_nnlo_e10.py, T/runsets/q3-nnlo-e10.runs, R/q3-nnlo-e10/ (chain.sh, chain.list), this file. T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3, R = /pscratch/sd/h/heinzm/nat-study/runs/Q3.

Not done or not verified: run outcomes (job pending). exe.txt does not exist in R/q3-nnlo-e10; the wrapper was identified from the run file's exe column (imsrg_stack_d1c.sh).

Notes: OMP_STACKSIZE is exported by the wrapper that every run line invokes, so each run inherits it; chain.sh itself does not set it.

Next: read the 20 runs when the job ends; compare 40Ca/16O at emax_imsrg 8 vs 10.
