Drafted /pscratch/sd/h/heinzm/nat-study/products/D2/USAGE.md (first line DRAFT, five parameters each with file:line) and BUILD.draft for build 654e758.

- Done-when check: `head -3 USAGE.md` shows DRAFT on line 1; all 5 parameter rows have file:line (read from agents/proj src, commit 654e7585; measured).
- Example lines copied from data/part-runs.txt (p-nat3-occnat1e-4, p-e4-e3b2-dE2); those runs used build 1ed0a9e, not 654e758.
- Status section copied from ANSWER.md; one added parenthetical flags F-D2-006 (unchecked) as newer than ANSWER.md.

## Notes

- The card's limit "crash at e3max < 3*emax_3body" is only partly backed by data/unit-e3scan.csv: the one crash is ms_e2_E4_k50 (and ref_e2_E4_k50); ms_e2_E2_k50 (e3max 2 < 6) passed. USAGE.md states what the file shows.
- threebody_cut_eps meaning for dE is stated generically; not verified against ThreeBodyCut.cc.
