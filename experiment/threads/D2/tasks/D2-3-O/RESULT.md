Done: threebody_projection moved from double_par to string_par in agents/proj, committed as 654e7585, build job 63365497 (nat-D2-build-654e758) submitted and PENDING.

Task D2-3-O. Done check: pass (jobs lists nat-D2-build-654e758 PENDING; git log -1 in agents/proj shows 654e7585).

| What | Value | Kind | Source file |
|---|---|---|---|
| Error cause | threebody_projection string "false" in double_par | measured | builds/3843f0d/libsci-zen3/make.log:112 |
| Reads of threebody_projection via .d( | none; only read is .s( at imsrg++.cc:919 | measured | grep in agents/proj/src |
| New commit | 654e7585 | measured | git log -1 in agents/proj |
| Build job | 63365497, PENDING | measured | nat.py jobs --thread D2 |

Jobs submitted: 63365497 nat-D2-build-654e758.
Files written: agents/proj/src/Parameters.hh (one line moved), this file.

Not done or not verified: the build itself (not yet run); other errors in make.log were not looked for beyond line 112.

Notes: the error output shown was only the Parameters.hh one; a later error could appear after this fix.

Next: when builds/654e758/CHECK exists, read it and make.log, then run the part job.
