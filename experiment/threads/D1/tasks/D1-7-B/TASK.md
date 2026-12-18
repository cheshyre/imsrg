# Task D1-7-B: Pair each HF-basis density of Q1 with a tested HO->HF matrix, so that it can be read at a larger e_big

Do this now: list the B0 directories in `/pscratch/sd/h/heinzm/nat-study/products/Q1/densities` and the files `*_C_HO2HF.mat` in the run directories of `/pscratch/sd/h/heinzm/nat-study/runs/Q1/` mp2e8, mp2e10, mp2e10h, mp2e12, mp2hw8.

Thread D1, cycle 7, task 2 of 2 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.

Why: `NAT_density_basis=transform` needs the HO->HF matrix of the run that wrote the density. Q1's B0 density runs did not save it. Q1's MP2 runs saved the matrix of the same HF problem, but from another run and often another build, so signs or orbitals could differ. A wrong sign of one HF orbital flips off-diagonal elements of the density, and the trace does not show it.

L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`, C = `L/experiment/threads/D1/tasks/D1-7-B`.

## Steps

1. Write `L/experiment/threads/D1/tools/check_transform.py`: for each B0 density in products/Q1/densities, find the MP2 run with the same nucleus, interaction, hw, and emax. Compare the args (Q1's input.txt against the MP2 run's args.txt): list every setting that differs, apart from basis, operators, emax_imsrg, and output names. Also compare EHF of both runs (Q1's checks.txt has it for the density run).
2. In the same script, read the matrix (armadillo binary: text header lines, then column-major doubles) and the density (format and orbit order: `L/experiment/threads/D1/knowledge/nat-construction.md` and the header of the file). Check C^T C = 1. Build the HO density T gamma T^T, and compute the r^2 sums for protons and neutrons with HO radial matrix elements (b^2 = hbar^2/(m c^2 hw)). Say which nucleon mass you used, and which sign convention of the HO functions makes the known case of step 3 work.
3. Calibrate on the known case first: the density `O_B1_e8_s6_Rank0_OBDM.dat` with `O_B1_e8_s6_Rank0C.mat`, both in `/pscratch/sd/h/heinzm/nat-study/runs/D1/xform/O_B1_e8_s6/`, must give 50.00296 (p) and 49.22856 (n) fm^2; the run printed 50.003128 and 49.228725. Then compute each pair and compare it with R2_p1 and R2_n1 of the density run (checks.txt, T3).
4. Test that the check can fail: for O16_EM1820 at emax 8, flip the sign of one HF column with a sizeable off-diagonal density element, and give the change of the r^2 sum. If the change is below the scatter of step 3, say so plainly: then this check does not exclude a sign error, and the result is "not verified".
5. Write `L/experiment/threads/D1/data/transform_pairs.csv`: density path, matrix path, differing settings, EHF difference, r^2 (p, n) computed and printed, relative differences, verdict (ok / not ok / no matrix).

## Done when

The CSV has one row per B0 density in products/Q1/densities, and the known case of step 3 is reproduced to 1e-4 fm^2.

## Write

`C/RESULT.md`, in the form of `L/experiment/framework/templates/RESULT.md`, plus the script and the CSV named above. Nothing else. Do not commit; the lead does.

## If something is off

- No matching MP2 run: verdict "no matrix", continue.
- The known case does not come out: stop after 10 minutes and report the numbers.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
