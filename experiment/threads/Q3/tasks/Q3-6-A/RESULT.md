# Result Q3-6-A

Compatible: Q1's e_big-10 / e_dens-10 16O density has the same (i,j) set as the emax-10 MP2 density file and 19 of 20 largest off-diagonal signs agree, so q3-l3p3-s/m/l were submitted (24 runs, 5 jobs).

Done check: pass (nat.py jobs lists the 5 new jobs; `ls runs/Q3/q3-l3p3-{s,m,l}/*/args.txt | wc -l` = 24).

| What | Value | Kind | Source file |
|---|---|---|---|
| Data lines Q1 / MP2 file | 322 / 322 | measured | products/Q1/densities/O16_EM1820_B0_ebig10_edens10/..._Rank0_OBDM.dat; runs/Q1/mp2e10/O16_EM1820_MP2_e10/..._Rank0_MP2_OBDM.dat |
| Same (i,j) set | yes | measured | same |
| Same (l,j2,tz2) per (i,j) | yes | measured | same |
| Entries with i>j | 0 / 0 | measured | same |
| Sum of diagonal gamma (unweighted) Q1 / MP2 | 5.832 / 5.875 | measured | same |
| Sign agreement, 20 largest off-diagonal of Q | 19 / 20 (threshold 18) | measured | same |
| Run files: lines s/m/l | 12 / 8 / 4 | measured | runsets/q3-l3p3-{s,m,l}.runs |
| emax=10, eta_criterion=1e-3 ds_0=0.01 | all lines | measured | same |
| perturbative_triples | 0 lines | measured | same |
| m, l: emax_3body_imsrg=4 e3max_imsrg=12 IMSRG3=true imsrg3_n7=true scratch=AUTO | all lines (8, 4) | measured | same |
| NAT_density_file (Q path) with NAT_density_basis=HF | 6 / 4 / 2 lines (B4x10/B5x10) | measured | same |
| use_HF_reference_in_NAT=true | 6 / 4 / 2 lines (B2x10/B5x10) | measured | same |
| Pre-existing run dirs for l3p3 | none | measured | runs/Q3/ |

Jobs (nat.py bundle, build tools/imsrg_stack_d1.sh):
- q3-l3p3-s (cpu-8x16, 01:30:00): 63388888, 63388889 (PENDING)
- q3-l3p3-m (cpu-4x32, 03:00:00): 63388890, 63388891 (PENDING)
- q3-l3p3-l (cpu-4x32, 05:00:00): 63388892 (PENDING)

Files written: this RESULT.md; run dirs under /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l3p3-{s,m,l}/ (by nat.py).

Not done or not verified: the sign check was on the 20 largest off-diagonal entries only; the one disagreeing entry was not examined. The reader behaviour was not re-read (taken from Q3-4-B).

Notes: none.

Next: when q3-l3p3-s finishes, check the reader log line "ReadDensityMatrix: read N entries ... skipped 0" in B4/B5 runs.
