# Result Q3-17-A

Both jobs were submitted: q3-nnlo-a (job 63533006, 40 runs, 24:00:00) and q3-nnlo-b (job 63533007, 10 runs, 16:00:00), both PENDING at 2026-12-20T11:09Z (nat.py jobs).

## Numbers
- All 10 checks of step 3 printed PASS (measured, output of T/tools/gen_nnlo.py): line counts 40 and 10, ids distinct, density/frozen/HF-reference keys by basis, eta_criterion and ds_0 everywhere, no 1820_EM_magic, files exist, density input.txt has same 2bme/3bme, basis words of B3x10 e6 and B5x10 e6 agree with Q2 ns10s args, density files identical by cmp.
- chain.list: R/q3-nnlo-a 40 lines, R/q3-nnlo-b 10 lines (measured, wc -l).
- Node-hours requested: 24 + 16 = 40 (assumed, one node each).

## Files
- /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/gen_nnlo.py
- T/runsets/q3-nnlo-a.runs, T/runsets/q3-nnlo-b.runs
- /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-nnlo-a, /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-nnlo-b

## Notes
- The step-3 path check found only 4 distinct paths (2bme, 3bme, density, wrapper) by regex; the Q2 args also carry Operators/omega_norm_max, which COMMON does not (compared basis words only, as the card says).
