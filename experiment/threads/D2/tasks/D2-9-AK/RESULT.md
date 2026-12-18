# Result D2-9-AK

D1's product a5f1544 is merged into D2.unittest as c63d4c3 (two conflicts, both in src/imsrg++.cc, resolved by keeping both sides), the build is queued as job 63393919 (PENDING), and prodreg (8 runs) is queued as job 63393973 (PENDING) with `--after 63393919`, submitted as one script because `bundle` refused (binary not yet built).

## Numbers
- Merge commit: c63d4c3 (measured, `git log`); agents/unittest clean (measured, `git status --short` empty).
- Build job 63393919, binary will be /pscratch/sd/h/heinzm/nat-study/builds/c63d4c3/libsci-zen3/imsrg++ (measured, nat.py output). Not yet built, CHECK not read.
- prodreg job 63393973, 00:20:00, 0.333 node-h (measured, `nat.py jobs --thread D2`). `nat.py runs --thread D2 --name prodreg` lists 8 runs, all pending.
- Script and run dirs: /pscratch/sd/h/heinzm/nat-study/runs/D2/prodreg/ (job_000.sh, per-run args.txt). Per-run timeout 1140 s (card form had 1680 for a 30 min job). Runs list: threads/D2/data/prodreg-runs.txt.

## Resolved conflicts (src/imsrg++.cc)
1. NAT block after `hf.GetNormalOrderedH`: kept D2's condition (`... or threebody_cut==occnat or ==thesis`) with D1's body (SetFrozenNAT, SetDensityIO, GetNaturalOrbitals).
2. After `modelspace_imsrg.SetReference( hole_map );`: D1's NAT_occ_imsrg block, then D2's `apply_threebody_cut();`, as the card required.

## Checks
- No conflict markers in src (grep, measured). `git diff HEAD^1 HEAD -- src` touches HFMBPT.cc/.hh, Parameters.hh, imsrg++.cc (D1 additions: 7 new params, SetFrozenNAT/SetDensityIO calls, NAT_occ_imsrg block); `HEAD^2` diff is D2's files. Read the imsrg++.cc and Parameters.hh diffs; did not read the HFMBPT diffs line by line.
- D2's threebody_* string params are in string_par, threebody_cut_eps in double_par (measured, Parameters.hh).

## Notes
- D1's `NAT_density_emax` (default "-1") sits in the string map in Parameters.hh, but imsrg++.cc reads it with `parameters.i(...)`, which uses int_par and returns 0. This is in D1's product as merged; it only matters for NAT_density_basis=transform. prodreg uses basis=HF. Not investigated or changed.
- Bundle fallback used as the card allowed; run dirs and args.txt created by me in the bundle form (scratch, intfile, flowfile appended).
