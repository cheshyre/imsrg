# Result Q3-3-A

All three run sets were submitted (32 runs in 7 jobs), all 7 jobs are PENDING, and 32 args.txt files exist.

## Numbers
- Step 1 checks (measured, `wc`/`grep` on the runsets): line counts 8, 16, 8; `perturbative_triples=true` and `omega_norm_max=50000` in 8/8 and 16/16; `IMSRG3=true imsrg3_n7=true` and `scratch=AUTO` in 8/8; `eta_criterion=1e-3 ds_0=0.01` in 32/32; imsrg_stack.sh is executable.
- Jobs (measured, `nat.py jobs --thread Q3`, all PENDING at 2026-12-17T14:10Z):
  - q3-tri-ns-b0-000: 63362121 (1.5 nh)
  - q3-tri-ns-nat-000..003: 63362122, 63362123, 63362124, 63362125 (3.0 nh each)
  - q3-n7t2-nat-000..001: 63362126, 63362127 (7.0 nh each)
- Requested node-hours: 1.5 + 4x3.0 + 2x7.0 = 27.5 (derived from the jobs listing).
- `ls .../runs/Q3/{q3-tri-ns-b0,q3-tri-ns-nat,q3-n7t2-nat}/*/args.txt | wc -l` = 32 (measured).
- Run directories: /pscratch/sd/h/heinzm/nat-study/runs/Q3/{q3-tri-ns-b0,q3-tri-ns-nat,q3-n7t2-nat}

## Notes
- The card's "at most 27" node-hours differs from the listing's 27.5. The listing's per-job figures are used as is, and I did not investigate the difference.
