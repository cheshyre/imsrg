# Task Q3-12-A: Submit the e_big-14 series with IMSRG(2)-density orbitals as three jobs

Do this now: open /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-n7t3-m.runs. Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3; write it out in full in every file and command.

Thread Q3, cycle 12, task 1 of 3 in this cycle. Time: about 20 minutes of your work. Node-hours: at most 128 (3 CPU nodes: 40, 40, 48 h).

Background: B4 and B5 are natural orbitals from the IMSRG(2) density at emax 12, read into an emax-14 basis; B1 and B2 are the MP2 partners. The number of jobs in the queue is the limit, not node-hours, so T/tools/chain.py (tested) packs an ordered run list into one node with 4 slots. Run line for chain.py: `<run_id> <wrapper> <imsrg++ arguments>`.

## Steps

1. Write T/tools/gen_l4.py, which builds the run lines. COMMON = the part of line `n7-O16-B2-e6-t4-E12` of T/runsets/q3-n7t3-m.runs from `2bme=` up to and including `valence_space=O16`. After COMMON:
   - basis part: B1 = `basis=NAT emax=14 emax_imsrg=<e>`; B2 = `basis=NAT use_HF_reference_in_NAT=true emax=14 emax_imsrg=<e>`; B4x14 = B1 + D; B5x14 = B2 + D; B0 = `basis=HF emax=<e>` (no emax_imsrg).
   - D = ` NAT_density_file=/pscratch/sd/h/heinzm/nat-study/products/Q1/densities/O16_EM1820_B0_ebig12_edens12/O16_EM1820_B0_ebig12_edens12_Rank0_OBDM.dat NAT_density_basis=transform NAT_density_transform=/pscratch/sd/h/heinzm/nat-study/runs/Q1/mp2e10/O16_EM1820_MP2_e12/O16_EM1820_MP2_e12_Rank0_C_HO2HF.mat NAT_density_emax=12`
   - N7 part for (a,b): `emax_3body_imsrg=<a> e3max_imsrg=<b> IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO`
   - ids: `n7-O16-<basis>-e<e>-t<a>-E<b>`; IMSRG(2) runs `i2-O16-<basis>-e<e>` (no N7 part).
   - wrapper: T/tools/imsrg_stack_d1c.sh, except where a step names another one.
2. Write T/runsets/q3-l4.runs, in exactly this order (37 lines): i2 e4, e6, e8 for B4x14 then B5x14 (6); N7 (4,12) e4 B4x14, B5x14 (2); (4,12) e6 B1, B4x14, B5x14 (3); (4,12) e8 B1, B4x14, B5x14 (3); (6,9) e6 B1, B4x14, B5x14 (3); (6,9) e8 B1, B4x14, B5x14 (3); (4,9) e6 B1, B4x14, B5x14 (3); (4,9) e8 B1, B4x14, B5x14 (3); (4,10) e8 B4x14, B5x14 (2); two splitting runs (2, see below); i2 e10 B4x14, B5x14 (2); (4,12) e10 B1, B4x14, B5x14 (3); (6,9) e10 B4x14, B5x14 (2).
   Splitting runs: lines `wns-n7-O16-B2x8-e6-t4-E8` and `wns-n7-O16-B5x8-e6-t4-E8` of T/runsets/q3-spl-n7.runs with `-e6-` changed to `-e4-` in the id and emax_imsrg=4, wrapper T/tools/imsrg_stack_d1.sh.
3. Write T/runsets/q3-l4-xl6.runs (4 lines): (6,12) e6 B1, B4x14, B5x14; then B2 e6 (6,12) with ` threebody_cut=occnat threebody_cut_eps=1e-8 threebody_cut_write=kept.txt` appended, id `c1e-8-n7-O16-B2-e6-t6-E12`, wrapper T/tools/imsrg_stack_d2.sh. Write T/runsets/q3-l4-xl8.runs (4 lines): (6,12) e8 B1, B4x14, B5x14; (6,12) e10 B0.
4. Check with a script: 37, 4, 4 lines; ids distinct; every B4x14/B5x14 line has NAT_density_file, NAT_density_transform, NAT_density_emax=12 and no other line has NAT_density_transform; every line has eta_criterion=1e-3 ds_0=0.01; both files in D exist. Also build `n7-O16-B2-e6-t4-E12`, `n7-O16-B2-e10-t6-E9` and `n7-O16-B0-e10-t6-E9` (the last two from T/runsets/q3-n7t4-l.runs) with the script and compare their arguments with the finished run lines as sets of words: they must be equal.
5. If all checks pass, submit in this order: q3-l4 (40:00:00), q3-l4-xl6 (40:00:00), q3-l4-xl8 (48:00:00). For each: `mkdir /pscratch/sd/h/heinzm/nat-study/runs/Q3/<set>`, then `python3 T/tools/chain.py T/runsets/<set>.runs /pscratch/sd/h/heinzm/nat-study/runs/Q3/<set> <time>`, then `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name <set> --time <time> /pscratch/sd/h/heinzm/nat-study/runs/Q3/<set>/chain.sh`.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` shows 3 new jobs, and `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-l4` lists 37 runs, none finished.

## Write

T/tools/gen_l4.py, the 3 run files, the 3 run directories, and T/tasks/Q3-12-A/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md, with the job ids. Nothing else. Do not commit.

## If something is off

- A check in step 4 fails -> submit nothing, record it, stop.
- nat.py refuses a set -> record the reason, continue with the next set.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.
