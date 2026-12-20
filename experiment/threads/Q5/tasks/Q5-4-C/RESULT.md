# Result Q5-4-C

Submitted cheaph (job 63519852, gpu_shared, 0.75 GPU node-h, PENDING) and cheapr (job 63519856, one regular CPU node, 3.0 node-h, PENDING, `--after 63517522,63519852`); `nat.py jobs` lists both and `nat.py runs --name cheapr` lists 32 runs.

| What | Value | Kind | Source |
|---|---|---|---|
| cheaph | 4 NNLOsat densities, e_dens 8 (O16, Ca40 x eta2, w1), 4 threads each, gpu2 build, 03:00:00 | measured (job list) | runs/Q5/cheaph/all.sh |
| cheapr | 32 readers, e_big 8, B4/B5, e_small 6/8, 16 at a time with 8 threads | measured | runs/Q5/cheapr/all.sh |
| Arg check cheaph | only intfile, flowfile, plus eta_criterion=1e-2 or omega_norm_max=1.0 differ from Q1 hard8gpu NNLOsat B0 e8 | measured | tools/gen_cheap8.py check |
| Arg check cheapr | all 32: only NAT_density_file, intfile, flowfile differ from partner | measured | data/cheap8_pairs.csv |
| Partners | es8 from Q2/s8im (build 43f9269), es6 from Q2/p8b (build e8c2cef); all 32 exist | measured | data/cheap8_pairs.csv (partner dir of every run) |

Jobs submitted: 63519852 (nat-Q5-cheaph), 63519856 (nat-Q5-cheapr). `--after` took both ids.
Files written: tools/gen_cheap8.py, data/cheap8_pairs.csv, runs/Q5/cheaph, runs/Q5/cheapr.

Not done or not verified: no run dir existed before for cheaph/cheapr (rc absent in cheaph; cheapr dirs created by the script, not otherwise checked). Missing-density reader writes rc 97 and returns without stopping others (not tested). Densities from cheapd EM1820 w1/ns e8: exist at submit time only if cheapd has finished them (cheapd running).

Notes: `--qos shared` needed `--gpus 1`, not `--cpus 32` (refused). es6 partners are all in p8b (not p8f), one build e8c2cef. The reader script uses the partner's build per run, so es6 and es8 readers differ in build.
