# RESULT D2-1-L

The unit-test driver now has mode=ref|mscheme, ModelSpace-default e3max, kept_file/kept_random and an m-scheme window on existing kets; commit 628d4c09 is on nat-experiment/D2.unittest and build job 63360421 (build dir /pscratch/sd/h/heinzm/nat-study/builds/628d4c0) is submitted (PENDING, not yet compiled, so the code is not verified to compile).

- Merge of nat-experiment/D2.kept into D2.unittest: clean, no conflict (measured).
- src/unit_test.cc: e3max only set if `e3max=` given; `mode=ref` (default) runs Test_comm* (ReferenceImplementations), `mode=mscheme` runs Mscheme_Test_comm*; `kept_file=` (lines p q r) or `kept_random=<f>` with `seed` (random subset of p<=q<=r triples with e<=emax_3body and E3<=e3max) call SetThreeBodyKeptTriples before the random operators; prints `SETUP ...` and `KEPT triples=<n> of <total>`. Test functions return only bool; their own "summed error" line carries the error number, the TEST line points to it.
- src/UnitTest.cc: in Mscheme_Test_comm223ss and Mscheme_Test_comm133ss (the only Mscheme tests with 3-body output among the N7 list) the (ijk)/(lmn) loop skips triples with `!Z_J.ThreeBody.IsKetInEMaxTruncations(...)` (includes kept list). GetMschemeMatrixElement_3b: GetKetIndex_withRecoupling already returns early for absent kets (read in code), so no throw expected; I added the same guard returning 0 at the top (derived from reading, not run).
- Script (not submitted): /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-chk3/run_unit.sh; logs ref_e1, ref_e2, mscheme_e2, ref_e2_k50, mscheme_e2_k50 (.log, each ends with rc=).
- Done-when: commit exists; nat.py jobs lists nat-D2-build-628d4c0 (PENDING, 63360421); script exists.

## Notes
- Could not compile here; compile errors, if any, appear only in the build job. Binary path /pscratch/sd/h/heinzm/nat-study/builds/628d4c0/libsci-zen3/unit_test is assumed from the earlier build layout (unit-base used builds/c13a0ed/libsci-zen3/unit_test).
