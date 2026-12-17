# Task D1-2-E: Write the D1 product files (BUILD, USAGE.md, test outputs list) for the T5-tested build

Do this now: `cat /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/data/t5.csv`.

Thread D1, cycle 2, task 5. Time: about 20 minutes of your work. Node-hours: 0.

P = `/pscratch/sd/h/heinzm/nat-study/products/D1` (create it)
L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1`
S = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io/src` (read only; `git -C .. show e8c2cef:src/Parameters.hh` etc. for the tested version)
COMMON = the common part of the lines of `L/tasks/D1-1-B/ref-b12.runs` (everything after the run id up to ` emax=`).

## Steps

1. Write `P/BUILD`, exactly one line: `/pscratch/sd/h/heinzm/nat-study/builds/e8c2cef/libsci-zen3/imsrg++` (check with `ls` that it exists).
2. Write `P/USAGE.md`. First line: one sentence saying what the build does and that T5 passed (|dE0| = 0 at 9 decimals for B1 and B2 at 8->6 and 14->8, run sets runs/D1/{ref-b12,t5-write,t5-read}). Then one section per parameter of build e8c2cef: `NAT_write_density`, `NAT_density_file`, `NAT_density_basis` (HF, HO); for each: meaning, default, the files it writes or reads (note that imsrg++ appends `_Rank0` to intfile, so the files are `<intfile>_Rank0_MP2_OBDM.dat` and `<intfile>_Rank0_C_HO2HF.mat`), and one example input line (COMMON + emax/emax_imsrg + the parameter; copy the exact argument lists from `runs/D1/t5-write/W_B1_e8_s6/args.txt` and `runs/D1/t5-read/R_B2_e8_s6/args.txt`). Get meanings from the code (S, HFMBPT.cc ReadDensityMatrix / SetDensityIO, Parameters.hh) and `L/knowledge/nat-construction.md`.
3. Add a section "In later builds, not yet in BUILD" listing `NAT_frozen` (build e0f6d48; tested by runs/D1/fno: frozen NAT keeps HF holes, F-D1-002), `NAT_density_basis=transform` with `NAT_density_transform` and `NAT_density_emax` (a1e4b71, untested), and `NAT_occ_imsrg` (a5f1544, untested), one line each, taken from `git -C /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io log --oneline -6` and Parameters.hh.
4. Write `P/TESTS.md`: the table of `L/data/t5.csv` and the list of run directories behind it (outputs stay in place; do not copy them).

## Done when

`cat P/BUILD` prints one existing path, and `P/USAGE.md` has an example line for each of the three parameters.

## Write

`L/tasks/D1-2-E/RESULT.md` (form of `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/framework/templates/RESULT.md`). Files only in P and `L/tasks/D1-2-E/`.

## If something is off

- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
