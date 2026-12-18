# Task Q3-6-A: Check Q1's 16O e_dens-10 density against the emax-10 MP2 density file, then submit the e_big-10 pilot q3-l3p3-s/m/l (B1/B2/B4/B5, e_small 4/6/8, IMSRG(2) and N7 at (4,12)).

Do this now: open `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-4-B/RESULT.md` (the same check done at e_big 8) and the three run files `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p3-{s,m,l}.runs`.

Thread Q3, cycle 6, task 1 of 1 in this cycle. Time: about 20 minutes of your work. Node-hours: at most 14 (q3-l3p3-s: 2 nodes cpu-8x16 01:30:00; q3-l3p3-m: 2 nodes cpu-4x32 03:00:00; q3-l3p3-l: 1 node cpu-4x32 05:00:00).

## Steps

1. Compare `Q=/pscratch/sd/h/heinzm/nat-study/products/Q1/densities/O16_EM1820_B0_ebig10_edens10/O16_EM1820_B0_ebig10_edens10_Rank0_OBDM.dat` with `M=/pscratch/sd/h/heinzm/nat-study/runs/Q1/mp2e10/O16_EM1820_MP2_e10/O16_EM1820_MP2_e10_Rank0_MP2_OBDM.dat` as in Q3-4-B: number of data lines, same (i,j) set with same (l,j2,tz2), no i>j entries, identical columns, unweighted diagonal sum, sign agreement of the 20 largest |off-diagonal| entries of Q. Short Python, standard library only.
2. Check the run files: `wc -l` gives 12 (s), 8 (m), 4 (l); every line has `emax=10`, `eta_criterion=1e-3 ds_0=0.01`, no `perturbative_triples`; m and l lines have `emax_3body_imsrg=4 e3max_imsrg=12 IMSRG3=true imsrg3_n7=true scratch=AUTO`; B4x10/B5x10 lines have `NAT_density_file=$Q NAT_density_basis=HF`; B2x10/B5x10 lines have `use_HF_reference_in_NAT=true`; no run id exists under /pscratch/sd/h/heinzm/nat-study/runs/Q3/.
3. Only if step 1 gives at least 18 of 20 signs agreeing and the same (i,j) set: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-l3p3-s --layout cpu-8x16 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p3-s.runs --time 01:30:00`
4. Same condition: `... bundle --thread Q3 --name q3-l3p3-m --layout cpu-4x32 --build <same> --runs <...>/runsets/q3-l3p3-m.runs --time 03:00:00` and `... bundle --thread Q3 --name q3-l3p3-l --layout cpu-4x32 --build <same> --runs <...>/runsets/q3-l3p3-l.runs --time 05:00:00`.
5. `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3`; record new job ids and states.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists 5 new jobs (q3-l3p3-s-000/001, q3-l3p3-m-000/001, q3-l3p3-l-000) and `ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l3p3-{s,m,l}/*/args.txt | wc -l` gives 24 — or, if step 1 failed, RESULT.md says so with the table and nothing was submitted.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-6-A/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`. Nothing else outside that directory (run directories are created by nat.py).

## If something is off

- Fewer than 18 of 20 signs agree, or the (i,j) sets differ → submit nothing; give the table in RESULT.md; stop.
- nat.py refuses → copy its reason into RESULT.md; do not work around it; stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
