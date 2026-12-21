# Task Q3-22-C: Tabulate EM1.8/2.0 without Omega splitting and the new (6,12) runs at e_small 8

Do this now: run `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py runs --thread Q3 --name q3-em-ns`.

Thread Q3, cycle 22, task 3 of 3 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. dE_N7 = E(N7) - E(IMSRG(2)), both at the same omega_norm_max. Energies in MeV.
16O, EM1.8/2.0. Jobs are running: use only runs whose file rc holds 0, except in step 3 where it is said.

## Steps

1. Splitting control, e_big 10, (4,12): write T/tools/cycle22_em.py and T/data/em_ns_cycle22.csv: for B1, B4, B2, B5 (x10) and e_small 4, 6, 8, scheme "none" from R/q3-em-ns (wns-i2-*, wns-n7-*) and scheme "default" from T/data/total_em_cycle21.csv (rows "ebig10 value", space (4,12)): E(IMSRG2), E(N7), dE_N7, run directories. Leave out what is not finished.
2. From it: steps e4->e6 and e6->e8 of dE_N7 and of E(N7) per basis in both schemes; |B4|-|B1| and |B5|-|B2| of the dE_N7 steps in both schemes where both runs exist; E(N7)(B4)-E(N7)(B1) and E(N7)(B5)-E(N7)(B2) in both schemes. Rule (fixed in cycle 18): a comparison is "not separable from the scheme" if the difference of the sizes changes by more than 0.01 MeV between the schemes and also changes its sign. Apply it only where all four numbers exist. Also compare the bases to the size of the scheme shift of dE_N7 itself.
3. (6,12) at e_big 14, e_small 6 and 8: B2 (R/q3-n7t4-xl e8, R/q3-n7t3-xl e6), B5x14 and B4x14 (R/q3-l4-xl8 e8, new; R/q3-l4-xl6 e6), B1 (e6 in R/q3-l4-xl6; its e8 run in R/q3-l4-xl8 is still running: take the last row of its .flow_Rank0 file, mark it "provisional, not finished", and give s and the norms of eta; also give B4x14's flow energy at the nearest s to judge what is left). IMSRG(2) partners: R/q3-l4/i2-O16-B4x14-e*, i2-O16-B5x14-e*, and the B1/B2 partners named in T/data/n7_correction_cycle20.csv. Write T/data/step_612_e8_cycle22.csv: E(IMSRG2), E(N7), dE_N7 at e6 and e8, the step e6->e8 of dE_N7 and of E(N7), |B5x14|-|B2|, |B4x14|-|B1|, E(N7) differences, run directories. Beside it the same steps at (4,9), (4,12), (6,9) for the same bases from n7_correction_cycle20.csv.
4. Checks: last sqrt(eta1^2+eta2^2+eta3^2) of the two new (6,12) runs against 1e-3; Core Energy of three rows of each new CSV against out.txt; equal settings (eta_criterion, ds_0, 2bme, 3bme, e3max, emax_3body_imsrg, e3max_imsrg) in args.txt of the (6,12) e8 runs of B2, B4x14, B5x14, B1; exe.txt (build) of these runs.
5. Count "BCH_Transform not converged" lines in the unsplit N7 out.txt files used in step 1.

## Done when

RESULT.md shows the tables of steps 1 to 3, the rule's outcome, and the check results.

## Write

T/tools/cycle22_em.py, the two CSV files, and T/tasks/Q3-22-C/RESULT.md in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit. Do not change existing scripts.

## If something is off

- A run listed as done has no energy -> leave it out, say so.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.
