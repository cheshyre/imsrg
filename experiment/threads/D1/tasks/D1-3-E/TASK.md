# Task D1-3-E: Submit the discriminating runs for the crash after flow step 0 (BLAS library, thread count, size)

Do this now: read `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-3-B/RESULT.md`, section "Proposed runs".

Thread D1, cycle 3, task 5 of 6. Time: about 25 minutes of your work. Node-hours: at most 1.0 CPU in total (three small bundles, time limit 00:20:00 each).

L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`, R = `/pscratch/sd/h/heinzm/nat-study/runs/Q4`, N = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`.
Runs file format: one run per line, `<runname> <args...>`; see `L/experiment/threads/D1/tasks/D1-3-D/xform2.runs`. Take the args from each source run's `args.txt` and change only what is stated; drop scratch/intfile/flowfile values that point into R and set `intfile=<runname> flowfile=<runname>.flow`.

## Steps

1. `L/experiment/threads/D1/tasks/D1-3-E/crashA.runs` (build openblas-zen3): copies of R/crash11/em1820_o16_B0_e10_nnonly, R/crash11/dn2lo394_o16_B0_e9_nn, R/crash10/dn2lo394_o16_B0_e10_nnonly (if it exists; else another crash10 NN-only run), unchanged inputs. Names `A_<source run name>`. Submit: `N bundle --thread D1 --name crashA --layout cpu-8x16 --build /pscratch/sd/h/heinzm/nat-prep/cpu/builds/openblas-zen3 --runs <file> --time 00:20:00` (check the build path has an `imsrg++`; if the binary lies in a subdirectory, pass that path).
2. `crashB.runs` (baseline build, 4 threads): the same three inputs, names `B_<source>`. `N bundle --thread D1 --name crashB --layout cpu-32x4 --build baseline --runs <file> --time 00:20:00`.
3. `crashC.runs` (baseline build, 16 threads as in the crash): R/crash11/dn2lo394_o16_B0_e9_nn with emax=6 and with emax=8, and R/crash11/em1820_o16_B0_e10_nnonly with emax=8; names `C_<source>_e6` etc. `N bundle --thread D1 --name crashC --layout cpu-8x16 --build baseline --runs <file> --time 00:20:00`.
4. `N jobs --thread D1` and record the three job ids.

## Done when

`N jobs --thread D1` lists the bundles crashA, crashB, crashC (or RESULT.md quotes the refusal line of each one that was refused).

## Write

`L/experiment/threads/D1/tasks/D1-3-E/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`) and the three .runs files. Nothing else.

## If something is off

- A layout name is refused: use the nearest listed layout with the same thread count meaning (4 threads for B, 16 for A and C), say which in RESULT.md.
- The openblas-zen3 build has no binary: skip step 1, say so.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop.
