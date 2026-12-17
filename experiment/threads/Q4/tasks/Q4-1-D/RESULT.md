Done: extract.py written and tested; the NAT14-8_1x32 row gives E_IMSRG = -126.999649.

Task Q4-1-D. Done check: pass (row NAT14-8_1x32 has E_IMSRG = -126.999649, equal to E_core in experiment/prep/e8/data/runs.csv).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| E_IMSRG, NAT14-8_1x32 | -126.999649 MeV | measured | /pscratch/sd/h/heinzm/nat-prep/e8/runs/c1/NAT14-8_1x32/out.log ("Core Energy") |
| E_IMSRG, NAT12-8_1x32 | -126.994387 MeV | measured | .../c1/NAT12-8_1x32/out.log |
| R2_p1 / R2_n1, NAT14-8 | 50.184443 / 49.394230 | measured | .../c1/NAT14-8_1x32/out.log |
| wall_s, max_rss_gb, NAT14-8 | 2456.2 s, 80.62 GB | measured | .../c1/NAT14-8_1x32/time.log |
| n_neg_occ, both prep NAT runs | 0 | measured | out.log NAT table (occNAT column) |

Jobs submitted: none.
Files written: experiment/threads/Q4/tools/extract.py, experiment/threads/Q4/data/test_extract_prep.csv, experiment/threads/Q4/tasks/Q4-1-D/RESULT.md.

Not done or not verified: Rp2 and Rn2 columns not tested (prep runs computed only R2_p1, R2_n1); the script assumes the line "Rp2_IMSRG: x" by analogy. args.txt/rc/out.txt/time.txt path not tested (prep names used). HF-basis path tested on c2 (HF8_16x8_r0: E_IMSRG -126.886466, B0), n_neg_occ empty there as expected.

Notes: Prep layout differs (out.log, time.log, meta.txt with args= and exit=); script accepts both names. Prep NAT runs use use_HF_reference_in_NAT=true, so they show as B2. "converged" is my definition (Core Energy printed and last-step |dE0| < 1e-6 MeV), since imsrg++ prints no flag.

Next: Run extract.py on the first finished Q4 set and check Rp2/Rn2 column names against a real output.
