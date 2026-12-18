# Result D2-9-AL

tools/check2.py is written and reproduces the F-D2-008 table on runs/D2/chk2: 8 pairs, FAIL for e3-dE4, nat3-occnat1e-6 and nat3-thesis1e-6 (dRp2 = +0.000177), TRIVIAL for the other five; on runs/D2/fix9 it runs without exception and gives 3 pairs, all MISSING.

## Numbers
Source: runs/D2/chk2/*/{out.txt,rc,args.txt,kept.txt,time.txt}, output in data/check2-chk2.csv. All measured (dE, dRp2 derived).
- dE = 0.000000000 in all 8 pairs; E values equal the F-D2-008 table.
- Rp2 s/j and dRp2 equal the F-D2-008 table (e.g. e3-dE4 6.337903 / 6.337726, +0.000177; dE2 -1e-6; e4-e3b2-dE2 +1e-6).
- max ||Eta_3||: 0 in five trivial pairs, 0.034830677 (e3-dE4), 0.037949053 (nat3 1e-6).
- same_list = yes and same_args = yes in all 8.
- fix9 (runs/D2/fix9): pairs f-s-e3-dE4, f-s-nat3-occnat1e-6, f-s-nat3-thesis1e-6, all MISSING (no rc).

## Notes
- Convergence = rc 0 and no "not converged" warning line in out.txt (derived rule; the card did not define it).
- Pair label is printed as `<s|n>-X~j`; the CSV has two extra columns at the end, kept_s and kept_j (kept-triple counts).
- Not committed, per the card.
