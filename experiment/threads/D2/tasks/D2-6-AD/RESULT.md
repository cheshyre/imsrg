# Result D2-6-AD

mode=proj is added to unit_test and committed as 1d0d6f6 in agents/unittest, and the build job 63386993 was submitted (nothing compiled or run yet, so the code is not compile-checked or verified).

## Design (written before coding)
- Full ModelSpace `ms` (no list) and cut ModelSpace `ms_cut` (same emax/e3max/reference, kept list set) coexist; no shared static state was hit while writing it (not tested at runtime).
- Random X (anti-Hermitian), Y (Hermitian) on `ms` as in mode=ref (same seed rule); 3b elements (lower triangle) zeroed via SetME_pn_ch unless bra and ket orbit triples are both in the kept set -> Xp, Yp.
- Zf = comm(Xp,Yp) on full space, then 3b part projected the same way.
- Xc, Yc on ms_cut: 0b, 1b, 2b copied; 3b copied per cut-channel ket pair via GetME_pn(Jpq_bra, Jpq_ket, twoJ, orbits) from Xp/Yp. Zc = comm(Xc,Yc).
- Compared: d0, d1 (max abs), d2 (max over 2b blocks), d3 (max over kept bra/ket pairs, lower triangle, Zf via GetME_pn, Zc via GetME_pn_ch); norm3 = sqrt(sum of squares of the compared Zf elements) (derived by my definition), n3kept = count. PASS if all d < 1e-10*(1+norm3).
- Output line: `PROJ <name> d0= d1= d2= d3= norm3= n3kept= PASS|FAIL`.

## Facts
- HEAD before my commit: d14fb7b9 "merge D2.proj ... into D2.unittest" (taken as the D2-6-AC merge; measured via git log).
- Commit: 1d0d6f6d (git log). Only src/unit_test.cc changed (+111/-3).
- Build: `nat.py build` returned job 63386993, hash 1d0d6f6, binary builds/1d0d6f6/libsci-zen3/unit_test (the build prints imsrg++ path; unit_test assumed built alongside, as for 97a9ca8); ready when builds/1d0d6f6/CHECK exists.
- Script: /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-proj/run_unit.sh (6 runs, not submitted). Repeated-orbit list: runs/D2/unit-ketscan/rep_e2E4.txt (84 triples).

## Notes
- Risk: SetME_pn_ch on the upper triangle was avoided; if storage needs it, the test will show it. If the build fails to compile, the cause will be in nat-D2-build-1d0d6f6's log.
