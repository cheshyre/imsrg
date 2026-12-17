# Result D2-1-K

The threebody cut now always goes through the separate IMSRG model space (commit 1ed0a9e), and build job 63360399 (nat-D2-build-1ed0a9e) is submitted and PENDING; it is not yet verified to compile or pass CHECK.

## Numbers
- Base commit 4ebff999 confirmed (measured, git log).
- Diff: src/imsrg++.cc only, 1 insertion, 2 deletions (measured, git show --stat).
- Condition at ~line 969 now also has `or (parameters.s("threebody_cut") != "none")`; `apply_threebody_cut()` removed from the else branch. With cut none the lambda returns immediately, so the default path is unchanged (read from code). THREEBODY_STORAGE print is after both branches, untouched.
- Build: /pscratch/sd/h/heinzm/nat-study/builds/1ed0a9e/libsci-zen3/imsrg++, usable when /pscratch/sd/h/heinzm/nat-study/builds/1ed0a9e/CHECK shows reference values (not yet read).

## Notes
- With a cut and no emax_imsrg given, the branch sets emax_imsrg=emax, e2max=2*emax, e3max=min(E3max,3*emax), emax_3body=emax (existing defaults in that branch); not tested.
