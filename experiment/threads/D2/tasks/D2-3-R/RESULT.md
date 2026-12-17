Partly done: by code reading, a truncation mismatch cannot explain the e3max=6 failures of comm231ss/132ss/232ss (every e3max, emax_3body and occupation cut is inert at emax=2, e3max=6, so m-scheme and J-coupled code sum over the same full space); the most likely cause is the m-scheme 3-body accessor for 3-body kets that exist only at E3>2. This is a hypothesis, not verified.

Task D2-3-R. Done check: pass (table below with file:line and one stated cause; nothing was run).

Code paths in /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest/src at 628d4c0 (read this cycle). Paths below are relative to src/.

| Test | m-scheme internal truncation | J-coupled internal truncation | ReferenceImplementations internal truncation | file:line |
|---|---|---|---|---|
| comm231ss | Sums a,b (occ>1e-6), c,d (1-occ>1e-6), all m, over all_orbits (not emax_3body); 3b input through GetMschemeMatrixElement_3b, which returns 0 if bra or ket triple fails IsKetInEMaxTruncations (emax_3body, E3<=e3max, kept list) | Orbits i,j,a,b,c,d must be in emax_3body; skips (a,b) or (c,d) if e+e+min(ei,ej)>E3max; reads 3b only if max(ea+eb+ej, ec+ed+ei)<=E3max (and the swapped pair) and the kept-triple guard; dE3max and occnat cuts inert (dE3max=999, occnat3cut=-1); loops over iket<ibra with prefactor na nb (1-nc)(1-nd) - (1-na)(1-nb) nc nd | None. All orbits, all J1, no occupation-based cut except occ product<1e-8; 3b out-of-range reads zero from storage | m: UnitTest.cc:1989-2090 (3b reads 2055-2061, occupation 2024-2040), accessor 719-777 (guard 740); J: Commutator.cc:2560-2693 (cuts 2611-2614, 2632-2635, 2654-2668); ref: ReferenceImplementations.cc:643-713 |
| comm132ss | Sums a (any), b in a's 1b channel, ma; weight (na-nb); output i<=j, i<=k, k<=l, mi=ji; 3b reads (i,j,b,k,l,a) through the same accessor (guard 740) | a, b in emax_3body; skips if ek+el+ea>E3max or ei+ej+eb>E3max; kept-triple guards on (k,l,a) and (i,j,b); output kets only if i,j,k,l in emax_3body | None. All a,b, weight (na-nb); out-of-range 3b reads zero | m: UnitTest.cc:2111-2210 (3b reads 2181-2182); J: Commutator.cc:2940-3030 (cuts 2985-3017); ref: ReferenceImplementations.cc:722-773 |
| comm232ss | Sums a,b,c (any), all m, occupation factor na nb (1-nc) + (1-na)(1-nb) nc, skipped if <1e-8; 3b reads via accessor (guard 740); output i<=j, i<=k, k<=l with fixed M | Commutator232.cc: expanded implementation with bases limited by emax_3body and e3max (e.g. lines 57-58, 70, basis_ab_e3max 151, occupation matrix GenerateOccsMatrix 167-168), kept-triple guards at 781, 800 | None. Loops over all c in all_orbits, 3b out-of-range reads zero | m: UnitTest.cc:2225-2440 (3b reads 2331-2338, occupation factor about 2312); J: Commutator232.cc:44-221 and 257+; ref: ReferenceImplementations.cc:785-951 |

Differences c13a0ed to 628d4c0 in src/UnitTest.cc (git diff, measured): only three hunks. (1) UnitTest.cc:740 new line in GetMschemeMatrixElement_3b: return 0 if either triple is not IsKetInEMaxTruncations. (2) and (3) lines 2790 and 2969: new skip in Mscheme_Test_comm223ss and comm133ss. None touches the bodies of Mscheme_Test_comm231ss/132ss/232ss. The guard at line 740 acts on the three tests but is inert at emax=2, e3max=6 without a kept list (no triple of orbits with e<=2 has E3>6; emax_3body=2 per the log header "SETUP emax=2 e3max=6 emax_3body=2"). The other differences in the driver (unit_test.cc) are the e3max default (old forced e3max=emax=2) and the kept-list option.

Reasoning (derived from the code above):
- At emax=2, e3max=6 nothing is cut anywhere: E3 <= 3*2 = 6, emax_3body=2 equals emax, no kept list, no occnat or dE3max cut. All three codes then sum over the full space. J-coupled vs reference agree to 2e-12 (D2-3-P, ref_e2.log), so J-coupled and reference agree with each other on the full space and the m-scheme is the odd one. The three failing m-scheme tests and comm133ss/comm331ss all read 3-body input through GetMschemeMatrixElement_3b; comm223ss (no 3-body input) passes at e3max=6 (2.15e-23, D2-3-P). comm231ss trouble lines (6, i=j in 2,3,6,7,8,9, errors 0.01-2.5) are in mscheme_e2.log.
- At e3max=2 only kets with E3<=2 exist, so only (0s,0s,x), (0s,0p,0p) type kets enter and the tests pass (1e-28). The new failures come from kets with E3>=3 that only exist at e3max>=3: e.g. three orbits in the 0p shell, or (0s,0p,0d/1s), or repeated orbits with higher e.
- Most likely cause: GetMschemeMatrixElement_3b (UnitTest.cc:719-777) mishandles 3-body kets that exist only for E3>=3, namely repeated-orbit kets (a==b==c, e.g. 0p3/2 of one species, E3=3) or repeated-orbit pairs with a third orbit of higher e. It applies only the pair rule Jab_max=j2-1 (line 751-752) and the pairwise Pauli test (lines 727-732), and sums the stored J-coupled element over every Jab, J with plain CGs (lines 754-777), while the J-coupled storage restricts these kets (ThreeBodyStorage.cc:240-271 recoupling conditions on a_in==b_in and a_in==c_in, twoJ>3*j2-3). Not verified: this is the same family as the comm133ss trouble lines (all with a repeated j=1/2 orbit, D2-3-P), but the comm231ss/132ss/232ss trouble lines carry only 1b/2b indices and cannot be classified.

Cheap confirming test (not run), existing binary at build 628d4c0, same settings otherwise, one line each in the pattern of runs/D2/unit-chk3/run_unit.sh:
  B=/pscratch/sd/h/heinzm/nat-study/builds/628d4c0/libsci-zen3/unit_test
  $B emax=2 reference=He4 mode=mscheme e3max=3
  $B emax=2 reference=He4 mode=mscheme e3max=4
  Also e3max=5 if needed. The first e3max at which comm231ss/132ss/232ss fail names the smallest 3-body kets that break the m-scheme reference. e3max=3 adds the (0p)^3 and (0s,0p,0d/1s) kets. If e3max=3 already fails, the cause is those kets; with e3max=4 and 5 one can see whether it grows with E3. If all of e3max=3..5 pass and only 6 fails, the cause lies in the E3=6 kets, (0d5/2)^3 and similar, and the hypothesis above is refuted.

| What | Value | Kind | Source file |
|---|---|---|---|
| m-scheme summed error comm231ss / 132ss / 232ss at e3max=6 | 8.04483 / 0.118833 / 53.0185 | measured (copied from D2-3-P table, not re-read) | runs/D2/unit-chk3/mscheme_e2.log via D2-3-P/RESULT.md |
| same at e3max=2 | 1.81e-28 / 2.67e-29 / 1.02e-27 | measured (copied from D2-3-P, not re-read) | runs/D2/unit-base/unit_e2_He4_seed1.log via D2-3-P/RESULT.md |
| Trouble lines in mscheme_e2.log (comm231ss, 132ss, 232ss, 133ss, 331ss) | 6, 4, 126, 84, 14 | measured (grep count) | /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-chk3/mscheme_e2.log |
| emax_3body | 2 | measured | mscheme_e2.log line 1 |
| UnitTest.cc hunks c13a0ed to 628d4c0 | 3 (lines 740, 2790, 2969) | measured | git diff |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/tasks/D2-3-R/RESULT.md.

Not done or not verified: the cause is a hypothesis from code reading; no run was made. Line ranges for the 232 tests and Commutator232.cc are approximate (from a grep and a partial read). The orbit-to-index mapping (0,1 = 0s; 2,3 = 0p1/2; 4,5 = 0p3/2; 6-9 = 0d; 10,11 = 1s1/2) is assumed from the standard ordering, not read.

Notes: Commutator.cc comm231ss lines 2633-2640 use `bra.op->occ_nat` for c,d and `ec` for d_ed (copy-paste slips); inert here (occnat3cut=-1, dE3max=999), not followed up.

Next: run the e3max=3 and e3max=4 m-scheme runs above (about minutes, one node) and read which tests fail first.
