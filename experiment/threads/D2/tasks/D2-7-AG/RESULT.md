# Result D2-7-AG

tools/parse_unit.py reproduces data/unit-ketscan.csv exactly (all 12 columns, 49 rows, diff empty after stripping CR), but the proj and ref branches are untested because unit-proj and unit-norep2 have no logs yet (only run_unit.sh).

## Done-when check (measured)
`python3 tools/parse_unit.py /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-ketscan 628d4c0` vs data/unit-ketscan.csv: `diff` on columns 1-12 (and on run,comm,sum_m,sum_J,err,result,rc) is empty. Note: the existing CSV has CRLF line ends (python csv default); the script writes the same, so even a raw diff of the first 12 columns matches. Extra columns d0..n3kept are appended (blank for mscheme/ref).

## Lines printed per commutator (src/unit_test.cc and src/UnitTest.cc at 1d0d6f61, read)
- Start of every run: `SETUP emax= e3max= emax_3body= mode=` ; with a kept list: `KEPT triples=N of TOTAL` (N = kept triples, TOTAL = all triples within e3max).
- mode=mscheme: `   Mscheme_Test_<comm>  sum_m, sum_J = a b    summed error = e  => PASS|FAIL` (a = sum over m-scheme elements of commutator, b = same summed from the J-coupled result; e = norm of difference, pass if |e|<1e-6; 3-body outputs compared only on existing kets), then `TEST <comm> PASS|FAIL (error: see 'summed error' line above)`. Failures also print `Trouble in Mscheme_Test_<comm> i,j,k,l,m,n = ...` lines (not parsed). Final `rc=` appended by run script.
- mode=ref: `   <tag>  sum_ref, sum_opt = a b    summed error = e  => PASS|FAIL` (Test_against_ref_impl: a = norm of reference-implementation result, b = norm of optimized result, e = norm of the difference; pass if |e|<1e-6), then the same `TEST <comm> ...` line. The tag text was not checked against a real ref log (none read this task); the script takes the first `comm...` token of the tag.
- mode=proj: `PROJ <comm> d0=.. d1=.. d2=.. d3=.. norm3=.. n3kept=N PASS|FAIL`: d0 = |0b diff|, d1 = max |1b diff|, d2 = max |2b diff|, d3 = max |3b diff| over kept (bra,ket) pairs, between cut-space result and projected full-space result; norm3 = norm of the projected full-space 3b result; n3kept = number of 3b (bra,ket) pairs compared; PASS if all d < 1e-10*(1+norm3). Unknown test name prints `PROJ <comm> FAIL unknown-test`. No `TEST` lines in proj mode; return code 0 if all pass.

## Script behavior
Streams each *.log in the run dir; mode from SETUP, n_triples from KEPT, rc from last `rc=` line (blank if absent); list from kept_file basename (or `random<frac>_s<seed>`) found in run_unit.sh `run <name> ...` lines. For proj rows: err = max(d0..d3) , sum_m/sum_J blank, d0..d3, norm3, n3kept in extra columns.

## Not done
- data/unit-proj.csv and data/unit-norep2.csv not written: runs/D2/unit-proj and unit-norep2 contain no *.log files (only run_unit.sh, lists) at read time. The proj and ref regexes were written from the source, not tested on real output.

## Notes
- None other.
