# Result Q4-6-A

The run set hwhard passed all checks and was submitted as 6 jobs, nat-Q4-hwhard-000 to -005 (job ids 63399659 to 63399664, 24 runs, cpu-4x32, 02:30:00, all PENDING at submission).

## Numbers
- Step 1 (measured, parsed hwhard.txt): 24 run lines; 8 groups (2 interactions x 2 hw x es 6/8), each with B1/B2/B3. B1 has no extra argument, B2 adds only `use_HF_reference_in_NAT=true`, B3 adds only `NAT_frozen=true`. Mismatches: 0.
- Step 2 (measured): 2bme, 3bme, fmt2, 3bme_type, file2*, file3*, hw, e3max, no2b_precision equal the four Q1/hw8gpu args.txt files (NNLOsat hw12/hw14, DN2LOGO394 hw12/hw20). A, reference, valence_space, method, Operators, basis, emax, emax_imsrg equal runs/Q4/intnat/nnlosat_o16_B1_eb14_es6/args.txt (emax_imsrg = 6 or 8 by name). Mismatches: 0.
- Step 3 (measured, builds/e0f6d48/CHECK): EHF = -104.7160805, Core Energy = -142.649636.
- Step 4 (measured, nat.py jobs --thread Q4): 6 hwhard jobs listed, run directory /pscratch/sd/h/heinzm/nat-study/runs/Q4/hwhard.

## Notes
- Run names use the prefix `dn2lo394` (not `dn2logo394`) for DN2LOGO394 lines; the matrix-element paths are correct, so this is only a label.
