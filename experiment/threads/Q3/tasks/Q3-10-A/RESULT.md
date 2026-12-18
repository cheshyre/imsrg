# Result Q3-10-A

The two Q1 densities were normalised to trace 16 (checks passed), the runsets were repointed, and 8 new jobs were submitted: 63408427 to 63408432, 63408434, 63408436.

## Numbers
- Trace factors (measured, normalise_obdm.py output): ebig10 trace 15.999999989457622, factor 1.0000000006588987; ebig8 trace 15.999999991432917, factor 1.0000000005354428.
- Checks (measured, recomputed from written files): |trace-16| 7.1e-15 (ebig10), 0 (ebig8); data lines 322/322 and 190/190; columns 1-7 identical; max |gamma_new/gamma_old - factor| 4.4e-16 for |gamma|>1e-6 (both).
- Products: /pscratch/sd/h/heinzm/nat-study/products/Q3/densities/O16_EM1820_B0_ebig{10_edens10,8_edens8}_norm/ (with README.md). Tool: T/tools/normalise_obdm.py.
- Runsets: git diff --stat shows 5 files changed, 12 insertions, 12 deletions (q3-l3p3-l, q3-l3p4-s, q3-l3p4-m, q3-l3p4-l, q3-l3p5-m). New: q3-l3n3-m.runs (4 lines, the n7-O16-B4x10/B5x10 lines), q3-l3n3-s.runs (8 lines: 6 i2 B4x10/B5x10 + i2-O16-B4x8norm-e6, i2-O16-B5x8norm-e6 without perturbative_triples).
- Jobs (nat.py bundle output): q3-l3n3-s 63408427; q3-l3n3-m 63408428; q3-l3p3-l 63408429; q3-l3p4-s 63408430, 63408431; q3-l3p4-m 63408432; q3-l3p4-l 63408434; q3-l3p5-m 63408436. Times as on the card.
- Done check: grep for "ebig10_edens10/O16" in args.txt of the 7 sets listed nothing (grep rc 1).

## Notes
- Step 4: nat.py jobs still listed 63388891, 63388892, 63396273, 63396276, 63396277, 63396281, 63398871 as PENDING after a minute; no run.info existed in the run directories of the 5 resubmitted sets, so I went on as the card allows. The old pending jobs may still be in the queue; not verified.
- Step 3: the card said "B4x10/B5x10 lines" of q3-l3p3-m; they carry ids n7-O16-..., which I used. q3-l3p3-m.runs and q3-l3p3-s.runs were not changed.
