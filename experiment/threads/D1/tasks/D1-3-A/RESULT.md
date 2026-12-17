# Result D1-3-A

NAT_density_emax is now an int parameter, committed as 27b2492e, and build job 63382131 (nat-D1-build-27b2492) is submitted; the build has not finished and is not verified.

- Commit (measured): 27b2492e in /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io; `git status --porcelain src` is empty.
- Diff stat (measured): src/Parameters.hh, 1 insertion, 1 deletion (entry moved from string_par to int_par, after "A", comment kept).
- Build job (measured): 63382131; binary will be /pscratch/sd/h/heinzm/nat-study/builds/27b2492/libsci-zen3/imsrg++, usable once builds/27b2492/CHECK shows the reference values.
- Other NAT_ parameters (measured by grep of Parameters.hh and imsrg++.cc lines 140-147): all other NAT_ entries are strings and are read with parameters.s; no further mismatch.
- HFMBPT.cc line 72 (read): `if (density_emax < 0 or density_emax == ms_this->GetEmax())` takes the first branch for -1; unchanged.

## Notes
- First sed edit garbled the "A" comment line; corrected with python before committing (diff shows only the intended change).
