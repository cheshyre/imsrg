Done: cost tables updated (48Ca e_dens 12 GPU row 6.734 node-hours, 52 new nat rows from b45 and nat12) and cost_summary.md written.

Task Q5-3-B. Done check: pass (tool ran without error; density_costs.csv and eta_savings.csv only gained rows; all 26 old nat_costs.csv rows are identical apart from the new last column `interaction`; every number in cost_summary.md is in a CSV).

| What | Value | Kind | Source file |
|---|---|---|---|
| 48Ca e_dens 12 GPU, wall | 48486 s, peak 57.4 GiB | measured | runs/Q2/d12ca48/Ca48_EM1820_B0_ebig12_edens12/time.txt |
| its share / node-hours | 0.5 / 6.734 (1 GPU would be 0.25 / 3.367) | share set by hand per lead; hours derived | data/density_costs.csv |
| new density rows | 1 (eta_savings: 3 rows) | measured | data/density_costs.csv, data/eta_savings.csv |
| new nat rows | 52 (b45 48: em1820 18, nnlosat 24, dn2lo394 6; nat12 4); total 78 (26 old) | derived | data/nat_costs.csv |
| 14->8 density from file (b45 B5h) | O16 0.184, Ca40 0.213, Ca48 0.219 | derived | data/nat_costs.csv |

Jobs submitted: none.
Files written: experiment/threads/Q5/tools/cost_table.py, data/density_costs.csv, data/eta_savings.csv, data/nat_costs.csv, data/cost_summary.md.

Not done or not verified: B2 14->12 for 16O does not exist (B1 given); no GPU run for 40Ca/48Ca at e_dens 10 and 16O/40Ca at 12, no CPU run for 48Ca at 12 ("none"); layout from job scripts for b45/nat12 read by the tool, not checked by hand.

Notes: the b45 runs are 0.02 to 0.08 node-hours cheaper than MP2-density NAT runs at e_small 8 in the same layout; cause not investigated. Row counts: 45 density, 42 eta_savings, 78 nat.

Next: use cost_summary.md for the e_big 14 cost-versus-gain comparison.
