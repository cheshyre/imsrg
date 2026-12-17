# Result D2-1-I

The occnat, thesis and dE kept-list builders are committed (4ebff99, parent e1c1a4f) behind `threebody_cut`, and build job 63359687 is submitted; the code is not compiled or tested yet (build pending).

## Numbers and sources
- Commit 4ebff99 in /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/kept, diff touches only src/CMakeLists.txt, src/Makefile, src/Parameters.hh, src/ThreeBodyCut.cc/.hh, src/imsrg++.cc (measured, `git show --stat`).
- Build job: 63359687 `nat-D2-build-4ebff99`, PENDING, binary will be /pscratch/sd/h/heinzm/nat-study/builds/4ebff99/libsci-zen3/imsrg++ (measured, nat.py jobs / build output).

## Changes (file:line, in src/)
- ThreeBodyCut.cc: `BuildKeptTriples(ModelSpace&, metric, eps)` and `WriteKeptTriples`. First argument is non-const `ModelSpace&` (not const as the card wrote), because `GetEFermi()` is non-const. Loops p<=q<=r over `orbits_3body_space_` (already emax_3body-limited), applies the E3max test as Setup3bKets does. occnat: prod |n|(1-|n|) >= eps. thesis: ñ = 1-|n| for cvq==0, |n| for cvq==2, max(|n|,1-|n|) for cvq==1, product >= eps. dE: sum |2n+l - e_F(tz)| <= eps. The thesis metric uses cvq (core=0) as the hole label, not occ>0.5.
- CMakeLists.txt: added to the ModelSpace library; Makefile: ThreeBodyCut.o added to the object list at the ThreeBodyChannel.o line.
- Parameters.hh: `threebody_cut_eps` (double, 0) and `threebody_cut_write` (string, "").
- imsrg++.cc: include at line 66; condition at ~612 now also calls `hf.GetNaturalOrbitals()` when `threebody_cut` is occnat or thesis (HF basis); `apply_threebody_cut` (~917-960) handles occnat|thesis|dE, writes the list if `threebody_cut_write` is set, prints `THREEBODY_CUT metric=<m> eps=<e> triples=<n> kets3=<n>`. Default and `file` paths unchanged.

## Step 3 answers
- Basis NAT: occ_nat is set by `hf.GetNaturalOrbitals()` in the NAT branch (imsrg++.cc ~624, HFMBPT.cc:57 `occ_nat = abs(Occ(i))`); not changed. Whether `use_NAT_occupations` or `use_HF_reference_in_NAT` alter it later was not checked.
- Survival into `modelspace_imsrg`: not preserved in the emax_imsrg-truncation branch. `modelspace_imsrg.Init(...)` rebuilds the orbits (Orbit constructor sets occ_nat=occ), and `SetReference` also resets it (the comment at HFMBPT.cc:123 says UpdateReference does this). Fix in my code: inside `apply_threebody_cut`, for occnat/thesis, occ_nat is copied from `modelspace` to `modelspace_imsrg` by (n,l,j2,tz2) just before building the list. This also changes occ_nat in `modelspace_imsrg` seen by existing `OccNat3Cut` code, only when threebody_cut is occnat/thesis. Orbit indices differ between the two spaces, so the written list uses `modelspace_imsrg` indices. Read from code; not verified by a run.

## Notes
- The e_fermi used by dE is whatever `modelspace_imsrg.e_fermi` holds at that point (from FindEFermi); not checked that it is set after Init.
