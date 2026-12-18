# Result Q3-7-B

All 16 e_big-10 pilot truncation runs (q3-l3p4-s/m/l) passed the checks and were submitted as 4 jobs; 16 args.txt exist and all jobs are PENDING.

## Numbers
- Checks (step 1, measured): all 16 lines have hw=16, EM1.8/2.0 files, e3max=24, eta_criterion=1e-3 ds_0=0.01, A=16, IMSRG3/n7=true, mp4=false, discard_residual_input3N=true, scratch=AUTO; no perturbative_triples, no OccNat3Cut; emax_3body_imsrg/e3max_imsrg match t and E in the id. Diff against the l3p3-m (e_small 6) and l3p3-l (e_small 8) lines of the same basis: only e3max_imsrg (9 vs 12) differs for t4, and e3max_imsrg plus emax_3body_imsrg (6 vs 4) for t6. B4x10/B5x10 point to /pscratch/sd/h/heinzm/nat-study/products/Q1/densities/O16_EM1820_B0_ebig10_edens10/O16_EM1820_B0_ebig10_edens10_Rank0_OBDM.dat (exists), NAT_density_basis=HF.
- Step 2 (measured): no q3-l3p4-* directory existed under /pscratch/sd/h/heinzm/nat-study/runs/Q3/.
- Jobs (measured, nat.py jobs --thread Q3): q3-l3p4-s 63396273 and 63396276 (2.75 h each, 8 runs), q3-l3p4-m 63396277 (6.25 h, 4 runs), q3-l3p4-l 63396281 (10.0 h, 4 runs); 63396276, 63396277, 63396281 shown PENDING (63396273 not in the tail I read, state not seen).
- Done check (measured): `ls .../runs/Q3/{q3-l3p4-s,q3-l3p4-m,q3-l3p4-l}/*/args.txt | wc -l` = 16.
- Thread cpu node-hours after submit: 264.7 of 1300 (nat.py output).

## Notes
- The s set was split by nat.py into 2 jobs (cpu-4x32 has 4 slots); cost 2x2.75 + 6.25 + 10.0 = 21.75 node-hours (derived), within the card limit.
