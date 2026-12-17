# Result: pert_triples_omega (default last, option bch) is implemented and committed as 0fb82aba, and build job 63382684 is submitted; not compiled or run yet.

Task D1-3-F. Done check: commit shown by git log, `git status --porcelain src` empty (measured), build job submitted (see below; the grep of `nat.py jobs` output is recorded under Notes).

- Hash: 0fb82aba "Triples: pert_triples_omega=bch combines all Omega pieces (default last = old behavior)" (measured, git log)
- Diff stat (measured): src/IMSRGSolver.cc 31 lines, IMSRGSolver.hh 2, Parameters.hh 1, imsrg++.cc 7; 38 insertions, 3 deletions.
- Build job id: 63382684 (measured, nat.py output). Binary (after the build finishes): /pscratch/sd/h/heinzm/nat-study/builds/0fb82ab/libsci-zen3/imsrg++ ; usable when builds/0fb82ab/CHECK shows reference values.
- Printed line in bch mode: `pert_triples_omega = bch, pieces = <n>, ||omega_tot|| = <norm>`. With Omega on disk: `ERROR: pert_triples_omega=bch with Omega on disk not supported` and return 0. Invalid value: `ERROR: pert_triples_omega must be last or bch, got <x>` and exit(EXIT_FAILURE) in imsrg++.cc.
- Parameter: string_par `pert_triples_omega`, default "last", read with parameters.s; setter SetPertTriplesOmega.

## GetPerturbativeTriples before/after (IMSRGSolver.cc ~1075)
Before: `Operator& omega = Omega.back();` ... `SetBCHSkipiEq1(true); Operator Htilde = Transform(*H_0); SetBCHSkipiEq1(false);` ... `comm223ss(omega, Htilde, Wbar)`.
After: mode "last" runs the same two calls (Htilde = Transform(*H_0) with the skip flag, comm223ss on Omega.back() via pointer); no output change intended. Mode "bch": omega_tot = Omega[0]; for i>=1 omega_tot = BCH_Product(Omega[i], omega_tot) (newer left); Htilde = BCH_Transform(*H_0, omega_tot) with skip flag only around that call; comm223ss uses a copy of omega_tot. Omega itself is not modified.

Not verified: piece order of BCH_Product (implemented as read at IMSRGSolver.cc:375; validation run tests it); the code has not been compiled (build job decides); `Operator omega_copy;` needs a default constructor (not checked, compile will show).

Notes: the Done-when `nat.py jobs` listing is recorded below.
63382684 nat-D1-build-0fb82ab PENDING 0.125 2026-12-17T21:21Z /pscratch/sd/h/heinzm/nat-study/builds/0fb82ab
# cpu node-hours of thread D1: 4.6 of 50
# cpu node-hours, all threads: 374.7 of 3200
# gpu node-hours of thread D1: 0.0 of 100
# gpu node-hours, all threads: 18.5 of 15000
