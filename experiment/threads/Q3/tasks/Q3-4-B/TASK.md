# Task Q3-4-B: Check that Q1's IMSRG(2) density file can be read by the D1 build as an HF-basis density, then submit the level-3 pilot sets q3-l3p-s and q3-l3p-m (B1, B2, B4, B5 at e_big 8).

Do this now: open `/pscratch/sd/h/heinzm/nat-study/products/D1/USAGE.md`.

Thread Q3, cycle 4, task 2 of 2 in this cycle. Time: about 25 minutes of your work. Node-hours: at most 19 (q3-l3p-s: 6 nodes cpu-4x32, 01:30:00; q3-l3p-m: 2 nodes cpu-4x32, 05:00:00).

Background: B4 = natural orbitals of the IMSRG(2) density with NAT reference, B5 = same orbitals with HF reference. The density is `/pscratch/sd/h/heinzm/nat-study/products/Q1/densities/O16_EM1820_B0_ebig8_edens8/O16_EM1820_B0_ebig8_edens8_Rank0_OBDM.dat` (HF basis, emax 8, written by a GPU build). The run lines read it with `NAT_density_file=<that path> NAT_density_basis=HF` at emax=8. The risk is that the file format or the sign convention of the HF orbitals differs from what the D1 build expects.

## Steps

1. Format: compare the header and data lines of the Q1 file with `/pscratch/sd/h/heinzm/nat-study/runs/D1/t5-write/W_B1_e8_s6/W_B1_e8_s6_Rank0_MP2_OBDM.dat` (same columns `i j l j2 tz2 n_i n_j gamma`? same orbit index numbering for emax 8? both full densities with holes near 1, or one of them a correction only? both upper triangle or one full?). Read the reader in the D1 source (`HFMBPT.cc`, ReadDensityMatrix; the source tree of build e8c2cef is named in /pscratch/sd/h/heinzm/nat-study/builds/e8c2cef/ or in D1's checkout /pscratch/sd/h/heinzm/nat-study/threads/D1/lead) and state whether it handles the Q1 file correctly (comment lines, triangle, symmetric fill).
2. Signs: for the 20 largest off-diagonal |gamma_ij| in the Q1 file (same l, j2, tz2), compare the sign with the same (i,j) element of the D1 MP2 file. Count agreements. (The D1 file uses the emax16 two-body file; the HF orbitals are nearly the same, the signs come from the eigen solver.)
3. Decide: compatible if the reader handles the format and at least 18 of 20 signs agree (or all disagreeing elements are tiny, |gamma| < 1e-4). If not compatible, write why in RESULT.md and stop without submitting.
4. If compatible: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-l3p-s --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p-s.runs --time 01:30:00`
5. If compatible: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread Q3 --name q3-l3p-m --layout cpu-4x32 --build /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh --runs /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l3p-m.runs --time 05:00:00`; then `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` and record the new job ids.

## Done when

Either RESULT.md states "not compatible" with the reason from step 1 or 2, or `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists 8 new jobs (q3-l3p-s-000..005, q3-l3p-m-000..001) and `ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l3p-{s,m}/*/args.txt | wc -l` gives 32.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-4-B/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`, with the sign table of step 2. Nothing else outside `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-4-B/` (run directories are created by nat.py).

## If something is off

- nat.py refuses → copy its reason into RESULT.md; do not work around it; stop.
- `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/imsrg_stack_d1.sh` missing or not executable → stop and say so.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
