Done: the 40Ca composite set compca is prepared (28 run directories, all.sh passes bash -n, nothing submitted) and both offline compose tests pass.

Task Q5-5-B. Done check: pass (bash -n OK; 28 run dirs, none with rc; args differ from the Q4 b45 sources only in intended keys; all pre-existing input files present; both offline tests pass).

| What | Value | Kind | Source file |
|---|---|---|---|
| Run dirs (2 writers, 2 checks, 24 composite) | 28 | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q5/compca/ |
| Gate energy em1820 40Ca B1 es6: rc 0, Core Energy | -334.374295 | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q4/h1nat/em1820_ca40_B1_eb14_es6/{rc,out.txt} |
| Gate energy nnlosat 40Ca B1 es6: rc 0, Core Energy | -272.901188 | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q4/ca40h/nnlosat_ca40_B1_eb14_es6/{rc,out.txt} |
| zero-delta max abs diff to input, EM1820 / NNLOsat | 1.0e-15 / 1.0e-15 (limit 1e-10) | measured | temp test (e10 MP2 as big, e8 as small), deleted |
| Composite with IMSRG(2) e8: trace Z+N, EM1820 | 39.9999999948 (limit 1e-6) | measured | same test |
| Composite trace Z+N, NNLOsat | 39.9999999936 | measured | same test |
| Min eigenvalue zd / composite, EM1820 | 1.1e-07 / -1.7e-06 | measured | same test |
| Min eigenvalue zd / composite, NNLOsat | -1.06e-02 / -5.9e-03 | measured | same test |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q5/lead/experiment/threads/Q5/tools/gen_compca.py; /pscratch/sd/h/heinzm/nat-study/runs/Q5/compca/all.sh, dens/ (empty), 28 run dirs with args.txt; this file.

Details. Args vs source (Q4 b45 B4/B5h/B5f): A=40, reference=Ca40, valence_space=Ca40 unchanged in all 28. Checks and composite runs differ only in NAT_density_{file,transform,emax}, intfile, flowfile (basis already transform); writers also in emax_imsrg=4, NAT_write_density, NAT_density_basis. Order in all.sh: es 8 before es 6, NNLOsat first. all.sh starts with the comp gate (GATE_FAILED in comp, or comp chk rc not 0, writes compca/GATE_FAILED, exit 1), then PY choice, build check, writers, compose (6 files), checks, known-energy gate (tolerance 5e-6), composite runs. Inputs not yet existing (made by the job): writer C matrices, dens/zd_* and dens/comp_*. All small MP2 files, matrices and B0 e8/e10 IMSRG(2) densities exist.

Not done or not verified: the all.sh gate and run logic was not executed (only bash -n); gen_compca.py's known-energy gate reuses the comp awk logic. The test used e10 MP2 as the big role, so e14 files are untested.

Notes: NNLOsat MP2 e10 density has a min eigenvalue of -1.06e-02 (negative occupation, data not error); not followed up.

Next: submit all.sh once the comp gate (O16 checks) has passed.
