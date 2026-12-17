Done: runs.csv has 16 rows (all run directories), t5.csv has 2 rows (both finished R_* runs, e8_s6): read, write and baseline agree to all printed digits (dE0 = 0.000000000 MeV, dRp2 = 0.000000 fm^2).

Task D1-1-H. Done check: pass (runs.csv 16 data rows = 16 runs listed by `nat.py runs --thread D1`; t5.csv 2 rows = 2 finished R_* runs).

| What | Value | Kind | Source file |
|---|---|---|---|
| t5 B1_e8_s6 E0 read / write / baseline (MeV) | -126.392345185 / -126.392345185 / -126.392345185 | measured | data/t5.csv |
| t5 B1_e8_s6 Rp2 read / write / baseline (fm^2) | 5.992704 each | measured | data/t5.csv |
| t5 B2_e8_s6 E0 read / write / baseline (MeV) | -126.382450918 each | measured | data/t5.csv |
| t5 B2_e8_s6 Rp2 read / write / baseline (fm^2) | 6.002795 each | measured | data/t5.csv |
| t5 all dE0 and dRp2 differences (read-write, read-baseline, write-baseline) | 0.000000000 | derived | data/t5.csv |
| fno e8_s6 E0_final B3 / B2n / B2 / B1 (MeV) | -126.386424359 / -126.382450918 / -126.382450918 / -126.392345185 | measured | data/fno.csv |
| fno e14_s8 E0_final B3 / B2n / B2 / B1 (MeV) | -127.028044411 / -126.999648926 / -126.999648926 / -126.987701825 | measured | data/fno.csv |
| fno e8_s6 e3Nat B3 / B2n / B2 / B1 (MeV) | 38.8514836 / 38.8514836 / 38.8514836 / 38.5907826 | measured | data/fno.csv |
| fno e14_s8 e3Nat B3 / B2n / B2 / B1 (MeV) | 38.7384376 / 38.7384376 / 38.7384376 / 38.5979037 | measured | data/fno.csv |
| FrozenNAT max (B3, both sizes) | 0.0 | measured | data/fno.csv |
| HybridRemovedNorm max B2n e8_s6 / e14_s8 | 2.6456798596e-04 / 2.5715732698e-04 | measured | data/fno.csv |

Full tables (copied from data/t5.csv and data/fno.csv; t5 columns as in the file):

t5.csv
| case | E0_read | E0_write | E0_baseline | dE0 r-w | dE0 r-b | dE0 w-b | Rp2_read | Rp2_write | Rp2_baseline | dRp2 r-w | dRp2 r-b | dRp2 w-b |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1_e8_s6 | -126.392345185 | -126.392345185 | -126.392345185 | 0 | 0 | 0 | 5.992704 | 5.992704 | 5.992704 | 0 | 0 | 0 |
| B2_e8_s6 | -126.382450918 | -126.382450918 | -126.382450918 | 0 | 0 | 0 | 6.002795 | 6.002795 | 6.002795 | 0 | 0 | 0 |

fno.csv
| size | basis | EHF | e3Nat | E0_final | FrozenNAT_max | HybridRemovedNorm_max |
|---|---|---|---|---|---|---|
| e8_s6 | B3 | -90.2587733 | 38.8514836 | -126.386424359 | 0.0 | |
| e8_s6 | B2n | -90.2587733 | 38.8514836 | -126.382450918 | | 2.6456798596e-04 |
| e8_s6 | B2 | -90.2587733 | 38.8514836 | -126.382450918 | | |
| e8_s6 | B1 | -90.2587733 | 38.5907826 | -126.392345185 | | |
| e14_s8 | B3 | -90.3188661 | 38.7384376 | -127.028044411 | 0.0 | |
| e14_s8 | B2n | -90.3188661 | 38.7384376 | -126.999648926 | | 2.5715732698e-04 |
| e14_s8 | B2 | -90.3188661 | 38.7384376 | -126.999648926 | | |
| e14_s8 | B1 | -90.3188661 | 38.5979037 | -126.987701825 | | |

Equal settings: each row compares runs with the same emax/emax_imsrg (e8_s6 = emax 8, emax_imsrg 6; e14_s8 = 14, 8), read from args.txt.
Run directories: /pscratch/sd/h/heinzm/nat-study/runs/D1/{ref-b12,t5-write,t5-read,fno}.

Jobs submitted: none.
Files written: experiment/threads/D1/tools/extract.py, data/runs.csv, data/failures.txt, data/t5.csv, data/fno.csv, tasks/D1-1-H/RESULT.md (under /pscratch/sd/h/heinzm/nat-study/threads/D1/lead).

Not done or not verified: R_B1_e14_s8 and R_B2_e14_s8 (t5-read) were still running (no rc, no time.txt); their fields are empty in runs.csv and they have no t5.csv row (they are listed in failures.txt only because rc is absent). Rp2_IMSRG is printed by the code with 6 decimals, so the Rp2 comparison is only to that precision.

Notes: HybridRemovedNorm max line appears only in B2n outputs (empty for others). Core_Energy column is the 6-decimal printed value; E0_final is the 9-decimal flow-table value.

Next: when the two e14_s8 R_* runs finish, rerun `python3 -I .../tools/extract.py` to add their t5.csv rows.
