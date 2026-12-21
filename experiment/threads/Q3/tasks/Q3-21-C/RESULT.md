Done: B5 - B2 of the step (4,12) -> (6,9) of dE_N7 moves by -0.0041 MeV between the schemes (below 0.01), so the (6,12) gain is separable from the scheme; at equal storage the density basis is smaller by more than 10% at 17.5M elements (ratio 0.87) but not at 100M (ratio 0.93), so "no consistent advantage".

Task Q3-21-C. Done check: pass (both tables, both rule outcomes, BCH count obtained; all runs read had rc 0).

Splitting table (e_small 6, e_big 8, MeV; all measured Core Energy, dE and steps derived; settings equal between schemes: basis, e_small, (4,12) and (6,9)). Source: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/splitting_cycle21.csv (run dirs in every row).

| Basis, scheme | E(IMSRG2) | E(N7) (4,12) | E(N7) (6,9) | dE_N7 (4,12) | dE_N7 (6,9) | step (4,12)->(6,9) |
|---|---|---|---|---|---|---|
| B2x8 default | -126.382408 | -126.521099 | -126.269064 | -0.138691 | 0.113344 | 0.252035 |
| B2x8 no splitting | -126.806398 | -126.649259 | -126.340621 | 0.157139 | 0.465777 | 0.308638 |
| B5x8 default | -126.418059 | -126.542875 | -126.303307 | -0.124816 | 0.114752 | 0.239568 |
| B5x8 no splitting | -126.811106 | -126.670165 | -126.378073 | 0.140941 | 0.433033 | 0.292092 |

B5 - B2 of the step: default -0.012467, no splitting -0.016546; change between schemes -0.004079 MeV (derived).
Cycle-15 rule: change 0.0041 < 0.01, so the "not separable from the scheme" statement does not apply; the sign and size of B5 - B2 agree in both schemes.
BCH_Transform not converged lines (measured, out.txt): 0 in each of the four q3-spl2-n7 runs (wns-n7-O16-B2x8-e6-t4-E12, -t6-E9, B5x8 likewise).

Cut table ((6,12), e6, e_big 10, build as in q3-cut3-l; uncut references from /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l3p5-m; partner errors from data/cut_error_cycle17.csv at the same target count). Source: data/cut_equal_cycle21.csv.

| Basis | Elements printed | Target (B1/B2 count) | E(cut) | E(uncut) | Error | Partner error | Ratio |
|---|---|---|---|---|---|---|---|
| B4 | 17515767 | 17530526 | -126.406279 | -126.933466 | 0.527187 | 0.604474 (B1) | 0.872 |
| B5 | 17515767 | 17530526 | -126.438182 | -126.966339 | 0.528157 | 0.602127 (B2) | 0.877 |
| B4 | 100660216 | 100530270 | -126.753141 | -126.933466 | 0.180325 | 0.193014 (B1) | 0.934 |
| B5 | 100660216 | 100530270 | -126.786224 | -126.966339 | 0.180115 | 0.19235 (B2) | 0.936 |

(all measured, error and ratio derived.)
Cycle-17 rule: error smaller by more than 10% needs ratio < 0.90; ratios are 0.87/0.88 at 17.5M but 0.93/0.94 at 100M, so the outcome is "no consistent advantage" (the advantage is 6 to 7% at the larger count).

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle21_tables.py, .../data/splitting_cycle21.csv, .../data/cut_equal_cycle21.csv, this file.

Not done or not verified: the checker has not reviewed these numbers; the counter-versus-printed element mismatch (up to 0.13% at 100M) is not treated.

Notes: default-scheme dE and steps reproduce data/n7_correction_cycle20.csv and splitting_cycle12.csv values.

Next: record both rule outcomes in the splitting and cut findings (F-Q3-015 and the splitting finding) and update ANSWER.md.
