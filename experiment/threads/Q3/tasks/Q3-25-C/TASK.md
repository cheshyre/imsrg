# Task Q3-25-C: Submit the growing three-body space in 16O (8,9) and 40Ca at (6,9) (two chains)

Do this now: read T/tools/gen_nnlo_e10.py (pattern for generator and checks), T/runsets/q3-nnlo-b.runs, T/runsets/q3-ca-nnlo2.runs, and T/runsets/q3-ca-nnlo3.runs.

Thread Q3, cycle 25, task 3 of 4 in this cycle. Time: about 20 minutes of your work. Node-hours: at most 72 (two nodes, chain.py 4x32: 48:00:00 and 24:00:00).
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files. (t,E) = (emax_3body_imsrg, e3max_imsrg).

## Steps

1. Write T/tools/gen_cycle25.py, which builds two run files only by editing existing lines.
   - T/runsets/q3-nnlo-89.runs, 4 lines: from n7-O16sat-B-e8-t6-E9 in q3-nnlo-b.runs with B = B1x10, B4x10, B3x10, B5x10: emax_3body_imsrg=6 -> 8, id n7-O16sat-B-e8-t8-E9.
   - T/runsets/q3-ca-69.runs, 14 lines: (i) from i2-Ca40sat-B3x10-e6 and -e8 in q3-ca-nnlo2.runs: add omega_norm_max=50000, ids wns-Ca40sat-B3x10-e6, -e8; (ii) from n7-Ca40sat-B3x10-e6-t4-E9 and -e8-t4-E9: add omega_norm_max=50000, ids wns-Ca40sat-B3x10-e6-t4-E9, -e8-t4-E9 (naming of q3-ca-nnlo3); (iii) from n7-Ca40sat-B-e6-t4-E9 and -e8-t4-E9 with B = B1x10, B4x10, B2x10, B5x10, B3x10: emax_3body_imsrg=4 -> 6, ids n7-Ca40sat-B-e6-t6-E9, -e8-t6-E9. Order: the 2 IMSRG(2) lines, the 5 e8 (6,9) lines, the unsplit N7 e8 and e6 lines, the 5 e6 (6,9) lines.
2. Checks in the script, PASS/FAIL: 4 and 14 lines; ids distinct and in no other runset; A=16 with reference=O16, A=40 with reference=Ca40; emax=10 once per line; emax_imsrg equals the e in the id; emax_3body_imsrg and e3max_imsrg equal the t and E in the id; omega_norm_max=50000 in the wns lines and no other; each line differs from its source only in the words named above; all paths exist.
3. If all pass, for SET = q3-nnlo-89 with TIME = 48:00:00 and SET = q3-ca-69 with TIME = 24:00:00: `mkdir R/SET`, `python3 T/tools/chain.py T/runsets/SET.runs R/SET TIME`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name SET --time TIME R/SET/chain.sh`.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists both sets, and their chain.list files have 4 and 14 lines.

## Write

The script, the run files, R/q3-nnlo-89/, R/q3-ca-69/, and T/tasks/Q3-25-C/RESULT.md (with the job ids) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change existing scripts. Do not wait for the jobs.

## If something is off

- A check fails, or nat.py refuses -> do not submit that set, write the reason into RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.
