# Task D1-7-A: Make one merged build (transform fix, D2 product, trace tolerance, recomputed occ_nat) and queue its test set mset

Do this now: `cd /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io && git status --short && git log --oneline -1` (expected: clean, 916139d7).

Thread D1, cycle 7, task 1 of 2 in this cycle. Time: about 30 minutes of your work. Node-hours: 0.125 (build) + 1.0 (one cpu node, 01:00:00).

S = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io` (code checkout, yours alone), L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`, C = `L/experiment/threads/D1/tasks/D1-7-A`, R = `/pscratch/sd/h/heinzm/nat-study/runs/D1`, N = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`. Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. You may not compile here: read your diffs carefully.

## Steps

1. In S: `git merge --no-ff c63d4c3` (D2's product; a dry run showed no conflict). Then check that `git diff 916139d7 HEAD -- src` holds only D2's changes, and that both `NAT_density_transform` and `threebody_cut` are in src/Parameters.hh.
2. In S/src/HFMBPT.cc, `GetNaturalOrbitals`: replace the trace check by the version of commit 1e46cfc1 (`git show 1e46cfc1 -- src/HFMBPT.cc`): tolerance 1e-6 if `density_file_in != "none"`, else 1e-8; print difference and tolerance; `exit(1)`. Take nothing else from that commit. Commit.
3. New parameter `NAT_occ_recompute` (string_par, default "false", next to NAT_occ_imsrg in src/Parameters.hh, read like NAT_occ_imsrg in src/imsrg++.cc). Reason: occ_nat is set before the re-sort by |occupation| and before the hybrid orthogonalization, so it can belong to other orbitals.
   - Add `arma::mat rho_HF;` as a member of HFMBPT, and set `rho_HF = rho;` in GetNaturalOrbitals directly before `DiagonalizeRho()` (rho is overwritten later in the function).
   - Add `void RecomputeNATOccupations();`: for every orbit i, new = (C_HF2NAT.t() * rho_HF * C_HF2NAT)(i,i). Print one line `occ_nat_recompute n l j2 tz2 <old occ_nat> <new signed>` with 10 digits (restore cout flags and precision after). Set Occ(i) = new and occ_nat = |new|.
   - In imsrg++.cc, call it only if the flag is true, in the `basis == "NAT"` branch, after the `use_HF_reference_in_NAT` block and before `GetNormalOrderedHNAT`. With the flag false nothing may change.
   - Commit. Then `N build --thread D1 --worktree S`; note the job id and BIN.
4. Write `C/mset.sh` in the form of `L/experiment/threads/D1/tasks/D1-6-A/xform3.sh` (args.txt, run.info, timeout, time.txt, out.txt, rc; `export OMP_STACKSIZE=1G`; 32 threads per run, same core lists). Run directories under `R/mset`, two waves of 4 runs with a `wait` after each wave, `timeout 1500` per run. Each run takes the named args.txt with intfile/flowfile (and scratch, if present: `mkdir -p` it) renamed, plus the change:

   | Wave | Run | Base args | Change |
   |---|---|---|---|
   | 1 | H_B1_e8_s6 | R/ref-b12/B1_e8_s6 | none |
   | 1 | D1_e8_s4 | R/dset/D1_e8_s4 | none |
   | 1 | D1r_e8_s4 | R/dset/D1_e8_s4 | NAT_occ_recompute=true |
   | 1 | D1hr_e8_s4 | R/dset/D1_e8_s4 | NAT_occ_recompute=true use_HF_reference_in_NAT=true |
   | 2 | Y_B1_e10_s6 | Y_B1_e10_s6 in xform3.sh | none |
   | 2 | P_B1_e10_s6 | Y_B1_e10_s6 in xform3.sh | density file and matrix of Q1, see below |
   | 2 | T_B1_e10_s6 | R/ref-b12/B1_e8_s6 | emax=10, density of Q1 at emax 10, see below |
   | 2 | S_nnlosat_B1_e8_s4 | /pscratch/sd/h/heinzm/nat-study/runs/Q4/intnat/nnlosat_o16_B1_eb14_es8 | emax=8 emax_imsrg=4 NAT_occ_imsrg=true NAT_occ_recompute=true |

   - P: `NAT_density_file=/pscratch/sd/h/heinzm/nat-study/products/Q1/densities/O16_EM1820_B0_ebig8_edens8/O16_EM1820_B0_ebig8_edens8_Rank0_OBDM.dat` and `NAT_density_transform=/pscratch/sd/h/heinzm/nat-study/runs/Q1/mp2e8/O16_EM1820_MP2_e8/O16_EM1820_MP2_e8_Rank0_C_HO2HF.mat`.
   - T: `NAT_density_file=/pscratch/sd/h/heinzm/nat-study/products/Q1/densities/O16_EM1820_B0_ebig10_edens10/O16_EM1820_B0_ebig10_edens10_Rank0_OBDM.dat NAT_density_basis=HF`. Its trace misses 16 by 1.05e-8, so the old check stopped it.
5. `bash -n C/mset.sh`, `mkdir -p R/mset`, then `N submit --thread D1 --name mset --time 01:00:00 --after <build job id> --run-dir R/mset C/mset.sh`.

## Done when

`N jobs --thread D1` lists the new build job and nat-D1-mset, and `git -C S status --short` is clean.

## Write

`C/RESULT.md`, in the form of `L/experiment/framework/templates/RESULT.md` (commits, build job, mset job, BIN, your own diff of steps 2 and 3). Nothing else outside C, S, R/mset. Do not commit in L; the lead does.

## If something is off

- The merge has a conflict: `git merge --abort`, quote it in RESULT.md and stop.
- `build` or `submit` refuses: quote the refusal in RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
