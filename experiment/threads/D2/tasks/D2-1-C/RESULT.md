# Result: unit_test driver written, committed (c13a0eda) and its build job 63357392 submitted; build not yet verified finished.

## Numbers
- Commit: c13a0eda "D2: unit_test driver for N7 commutator m-scheme tests" in /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest (measured, git log).
- Build job id 63357392 (measured, nat.py build output). Build dir /pscratch/sd/h/heinzm/nat-study/builds/c13a0ed; expected binary /pscratch/sd/h/heinzm/nat-study/builds/c13a0ed/libsci-zen3/unit_test (derived from the printed imsrg++ path; usable after builds/c13a0ed/CHECK exists).
- Changed files: src/unit_test.cc (rewritten), tools/build-perlmutter.sh (`make -j"$jobs" imsrg++ unit_test`). UnitTest.cc untouched.

## Command line for the lead
`/pscratch/sd/h/heinzm/nat-study/builds/c13a0ed/libsci-zen3/unit_test emax=2 reference=He4 [n7=true] [tests=comm330ss,...] [seed=1] [e3max=<emax>]`
Job script (not submitted): /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/tasks/D2-1-C/run_unit.sh (OMP_NUM_THREADS=8). Output lines `TEST <name> PASS|FAIL`; exit code nonzero on any failure.

## Notes
- The existing Mscheme_Test_* functions return only bool and print a "summed error" line; no max abs diff is available without changing test logic, so the TEST line prints `maxabsdiff=n/a(see summed error line above)`. Take the error from the preceding line in the log.
- Driver uses e3max=emax by default (original used 2); tests use Mscheme_Test_* (m-scheme vs J-coupled), not the Test_against_ref_impl variants. Not compiled by me; compile success unverified until the build job finishes.
- `nat.py jobs --thread D2` lists build job 63357392 (nat-D2-build-c13a0ed, PENDING at submission) (measured).
