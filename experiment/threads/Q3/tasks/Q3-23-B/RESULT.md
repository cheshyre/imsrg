# Result Q3-23-B

The NN-only emax-4 test (12 runs, ids O16satNN) passed all checks and was submitted as job 63586766 (q3-e4nn, 1 node, 03:00:00, PENDING at submission).

## Numbers
- Run file /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-e4nn.runs: 12 lines (8 i2 incl. wns-i2, 4 n7 default splitting) (measured).
- gen_e4nn.py checks: 12 lines, ids distinct and new, 3bme=none once and no removed words, 2bme unchanged, otherwise equal to source, paths exist: all PASS (measured).
- chain.list /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-e4nn/chain.list: 12 lines (measured).
- nat.py jobs --thread Q3 lists 63586766 nat-Q3-q3-e4nn PENDING (measured).
- Spelling: the code tests `input3bme != "none"` at src/imsrg++_mf.cc:219 and 726, and `input3bme=="none"` at :463 (particle_rank 2); also src/imsrg++_3n_combine.cc:221,464,513. So `3bme=none` is accepted (read from code). No earlier args.txt with 3bme=none was found by grep, so it was not seen in a past run.

## Notes
- First run of the script had a FAIL from a bug in my own check (prefix 3bme= matched 3bme=none); fixed the check, no change to the run lines, rerun all PASS.
