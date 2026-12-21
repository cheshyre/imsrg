Done: cheapb table complete, 36 of 36 runs read, 0 without rc, all gates ok/ok; w1 shifts are -0.12 to -0.34 keV, eta2 at e_small 6 is -10.6 to -11.8 keV for 40Ca.

Task Q5-9-A. Done check: pass (`grep -c . data/cheapb.csv` gave 37).

Per variant, dE_keV min/max (measured energies, derived differences; source L/data/cheapb.csv, L = /pscratch/sd/h/heinzm/nat-study/threads/Q5/lead/experiment/threads/Q5; n = runs per cell):

| variant | nucleus | e_small | n | min dE_keV | max dE_keV |
|---|---|---|---|---|---|
| eta2 | 16O | 6 | 4 | 0.689 | 3.564 |
| eta2 | 16O | 8 | 4 | 0.814 | 3.212 |
| eta2 | 40Ca | 6 | 4 | -11.791 | -10.618 |
| eta2 | 40Ca | 8 | 4 | 0.297 | 2.676 |
| eta3 | 16O | 6 | 4 | 0.116 | 0.815 |
| eta3 | 16O | 8 | 4 | 0.064 | 0.769 |
| eta3 | 40Ca | 6 | 4 | -0.841 | -0.441 |
| eta3 | 40Ca | 8 | 4 | 0.030 | 0.435 |
| w1 | 16O | 8 | 2 | -0.344 | -0.331 |
| w1 | 40Ca | 8 | 2 | -0.251 | -0.117 |

w1 has only e_small 8 rows; no other variants are present. Gate column: all 36 rows ok/ok (no FAIL).

w1 rows (verbatim from the csv; args_diff is empty in all four):

| nucleus | basis | e_dens | e_small | dE_keV | dRch_1e4fm | partner_dir | args_diff |
|---|---|---|---|---|---|---|---|
| ca40 | B5 | 8 | 8 | -0.251 | 0.0 | /pscratch/sd/h/heinzm/nat-study/runs/Q2/p14ca/em1820_ca40_B5_eb14_ed8_es8 | (empty) |
| ca40 | B5 | 10 | 8 | -0.117 | 0.1 | /pscratch/sd/h/heinzm/nat-study/runs/Q4/b45/em1820_ca40_B5h_d10_eb14_es8 | (empty) |
| o16 | B5 | 8 | 8 | -0.344 | 0.1 | /pscratch/sd/h/heinzm/nat-study/runs/Q2/p14o/em1820_o16_B5_eb14_ed8_es8 | (empty) |
| o16 | B5 | 10 | 8 | -0.331 | 0.0 | /pscratch/sd/h/heinzm/nat-study/runs/Q4/b45/em1820_o16_B5h_d10_eb14_es8 | (empty) |

Runs with rc != 0 or no Core Energy line: none (script reported 0 without rc), so no causes to name.

Jobs submitted: none.
Files written: L/data/cheapb.csv, L/data/cheapb.md, L/tasks/Q5-9-A/RESULT.md.

Not done or not verified: out.txt tails were not read, since no run failed.

Notes: eta2/eta3 rows with e_dens 8 and basis B4 carry a nonempty args_diff (NAT_density_transform path, emax 14 vs 8); not followed up.

Next: lead to take the eta2 40Ca e_small 6 offset (about -11 keV) against its near-zero value at e_small 8.
