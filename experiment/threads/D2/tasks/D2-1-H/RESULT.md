# Result D2-1-H

The two string parameters `threebody_cut` and `threebody_cut_file` were moved from the double map into `string_par`, committed as e1c1a4f, and build job 63359023 (nat-D2-build-e1c1a4f) was submitted; it was PENDING when read. Not verified: whether the build compiles.

## Numbers
- Fix commit: e1c1a4f, 1 file changed (src/Parameters.hh, 2 insertions, 2 deletions) (measured, `git show --stat HEAD` in /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/kept).
- Job 63359023, 0.125 node-hours, PENDING (measured, `nat.py jobs --thread D2`). Build dir /pscratch/sd/h/heinzm/nat-study/builds/e1c1a4f; usable when its CHECK file shows the reference values.
- imsrg++.cc reads both with `parameters.s(...)` (lines 919, 926), as required (measured, grep).
- ModelSpace.hh includes <array> and <set>; `IsThreeBodyTripleKept` is declared const (measured, grep). No other obvious compile errors found.

## Notes
- Compile result not yet known.
