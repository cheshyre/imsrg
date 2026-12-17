Compatible: Q1's IMSRG(2) density file has the format the D1 reader expects and 20 of 20 largest off-diagonal signs agree with the D1 MP2 file, so q3-l3p-s (6 jobs) and q3-l3p-m (2 jobs) were submitted (32 runs).

Task Q3-4-B. Done check: pass (nat.py jobs lists 8 new jobs; `ls runs/Q3/q3-l3p-{s,m}/*/args.txt | wc -l` = 32).

| What | Value | Kind | Source file |
|---|---|---|---|
| Data lines Q1 / D1 file | 190 / 190 (228 lines each incl. comments) | measured | products/Q1/densities/O16_EM1820_B0_ebig8_edens8/..._Rank0_OBDM.dat; runs/D1/t5-write/W_B1_e8_s6/W_B1_e8_s6_Rank0_MP2_OBDM.dat |
| Same (i,j) set and same (l,j2,tz2) per (i,j) | yes | measured | same two files |
| Entries with i>j (upper triangle only) | 0 in both | measured | same |
| Columns | i j l j2 tz2 n_i n_j gamma, identical 2-line header | measured | same |
| Sum of diagonal gamma (unweighted) Q1 / D1 | 5.832 / 5.874 | measured | same |
| Sign agreement, 20 largest off-diagonal | 20 / 20 | measured | same |
| Reader | skips '#' and empty lines; maps by (n,l,j2,tz2), not file index; fills rho(a,b)=rho(b,a); HF basis used as is | measured (source read) | threads/D1/agents/density-io/src/HFMBPT.cc, HFMBPT::ReadDensityMatrix (build e8c2cef source) |

Sign table (i,j; (l,j2,tz2); Q1 gamma; D1 gamma; all agree):
(0,10) 0,1,-1: -2.934e-02 / -1.780e-02. (1,11) 0,1,1: -2.934e-02 / -1.801e-02. (4,18) 1,1,-1: 1.773e-02 / 1.545e-02. (8,26) 2,3,-1: 1.535e-02 / 1.050e-02. (9,27) 2,3,1: 1.510e-02 / 1.044e-02. (5,19) 1,1,1: 1.391e-02 / 1.202e-02. (10,28) 0,1,-1: 1.032e-02 / 6.373e-03. (11,29) 0,1,1: 1.005e-02 / 6.293e-03. (0,28) 0,1,-1: -9.933e-03 / -3.731e-03. (6,24) 2,5,-1: 9.794e-03 / 6.867e-03. (1,29) 0,1,1: -9.132e-03 / -3.457e-03. (7,25) 2,5,1: 9.069e-03 / 6.577e-03. (3,39) 1,3,1: -7.288e-03 / -1.554e-03. (8,52) 2,3,-1: 7.059e-03 / 5.497e-03. (9,53) 2,3,1: 7.007e-03 / 5.541e-03. (2,38) 1,3,-1: -6.730e-03 / -7.969e-04. (26,52) 2,3,-1: 6.292e-03 / 5.381e-03. (27,53) 2,3,1: 5.835e-03 / 5.070e-03. (5,41) 1,1,1: -4.811e-03 / -3.475e-03. (10,54) 0,1,-1: 4.315e-03 / 3.281e-03.

Jobs submitted (nat.py bundle, cpu-4x32): q3-l3p-s 63365620, 63365622, 63365623, 63365624, 63365625, 63365626 (01:30:00, 24 runs); q3-l3p-m 63365627, 63365628 (05:00:00, 8 runs). All PENDING at last look.
Files written: this RESULT.md; run dirs /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l3p-{s,m}/ (by nat.py).

Not done or not verified: the checkout threads/D1/lead does not contain ReadDensityMatrix; I read the source in threads/D1/agents/density-io (the build.sh of e8c2cef points there), not a diff against the binary. Whether the Q1 file is a full density (holes near 1) was judged from diag 0,0 = 0.964 (Q1) vs 0.971 (D1), both full densities; the trace over all orbits with (2j+1) not computed.

Notes: job id 63365621 is absent from the s-list (not ours, assumed taken by another submission).

Next: when q3-l3p-s finishes, check the reader log line "ReadDensityMatrix: read N entries ... skipped 0" in B4/B5 runs.
