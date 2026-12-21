# Task Q3-25-B: Submit the recipe test in IMSRG(3)-N7 at e_big 14 (one chain, 16 h)

Do this now: read T/tools/gen_nnlo_e10.py (pattern for generator and checks), T/runsets/q3-ca-nnlo2.runs, T/runsets/q3-l4.runs, and /pscratch/sd/h/heinzm/nat-study/runs/Q5/onerun/nnlosat_ca40_B5f_eb14_tb10_es8_w1/args.txt.

Thread Q3, cycle 25, task 2 of 4 in this cycle. Time: about 20 minutes of your work. Node-hours: at most 16 (one node, chain.py 4x32, 16:00:00).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.

## Steps

1. Write T/tools/gen_eb14.py, which builds T/runsets/q3-eb14.runs (18 lines) only by editing existing lines; wrapper T/tools/imsrg_stack_d1c.sh in every line.
   - 40Ca NNLOsat, from the i2-Ca40sat-B3x10-e8 and n7-Ca40sat-B3x10-e8-t4-E9 lines of q3-ca-nnlo2.runs: emax=10 -> emax=14 and emax_imsrg = 6, 8, 10. Basis B3x14 (NAT_frozen=true, no density file) and basis BFx14: the same line plus the four NAT_density_* words exactly as in Q5's args.txt. Ids i2-Ca40sat-B3x14-e6, n7-Ca40sat-BFx14-e6-t4-E9, and so on: 6 i2 and 6 N7 lines.
   - 16O EM1.8/2.0, basis B3x14, from the lines i2-O16-B5x14-e8, n7-O16-B5x14-e8-t4-E12, n7-O16-B5x14-e8-t6-E9 of q3-l4.runs and the matching e6 lines: remove use_HF_reference_in_NAT=true and all NAT_density_* words, add NAT_frozen=true. Ids i2-O16-B3x14-e6, n7-O16-B3x14-e6-t4-E12, n7-O16-B3x14-e6-t6-E9 and the same at e8: 2 i2 and 4 N7 lines.
   - Order: all 8 i2; 40Ca N7 at e10, e8; 16O N7 (6,9) e8, e6; 40Ca N7 e6; 16O N7 (4,12) e8, e6.
2. Checks in the script, PASS/FAIL: 18 lines; ids distinct and in no other runset; emax=14 once per line; emax_imsrg equals the e in the id; A and reference fit the nucleus; NAT_frozen=true in every line; use_HF_reference_in_NAT in no line; the four NAT_density_* words in all BF lines and no other, equal to Q5's; eta_criterion=1e-3 and ds_0=0.01 in every line; no omega_norm_max; scratch=AUTO in all N7 lines; all paths exist.
3. If all pass: `mkdir R/q3-eb14`, `python3 T/tools/chain.py T/runsets/q3-eb14.runs R/q3-eb14 16:00:00`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name q3-eb14 --time 16:00:00 R/q3-eb14/chain.sh`.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-eb14, and R/q3-eb14/chain.list has 18 lines.

## Write

The script, the run file, R/q3-eb14/, and T/tasks/Q3-25-B/RESULT.md (with the job id) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change existing scripts. Do not wait for the job.

## If something is off

- A check fails, or nat.py refuses -> submit nothing, write the reason into RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.
