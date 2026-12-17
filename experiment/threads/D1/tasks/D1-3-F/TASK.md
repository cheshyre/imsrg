# Task D1-3-F: Implement full-Omega perturbative triples behind a new parameter, commit, and submit the build

Do this now: `git -C /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io log -1 --oneline` (must show 27b2492e; your own checkout, edit code only there; no other agent edits it now).

Thread D1, cycle 3, task 6 of 6. Time: about 30 minutes of your work. Node-hours: about 0.13 (build job). Do not compile here.

W = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io`
L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`
Design: `L/experiment/threads/D1/tasks/D1-3-C/RESULT.md`, sections 1 and 3 (fix (b)).

## Steps

1. Add a string parameter `pert_triples_omega` with default `"last"` to `string_par` in `W/src/Parameters.hh` (read it with `parameters.s`, not `.i`). Pass it to the IMSRGSolver (a setter, e.g. `SetPertTriplesOmega(std::string)`, member default "last"), in `W/src/imsrg++.cc` where `perturbative_triples` is handled.
2. In `W/src/IMSRGSolver.cc` `GetPerturbativeTriples`: if the mode is `"last"`, the code path is exactly the current one (no output change). If `"bch"`: build `omega_tot` from all pieces with `Commutator::BCH_Product` in the order of IMSRGSolver.cc ~375 (newer piece on the left), Htilde = BCH_Transform(*H_0, omega_tot) with SetBCHSkipiEq1(true) only around that call, and use omega_tot in comm223ss. Print `pert_triples_omega = bch, pieces = <n>, ||omega_tot|| = <norm>`. If pieces were written to scratch (n_omega_written > 0), print `ERROR: pert_triples_omega=bch with Omega on disk not supported` and return 0 for the triples (do not crash).
3. Any other mode value: print an ERROR line and exit(EXIT_FAILURE) at parameter reading.
4. `git -C W commit -am "Triples: pert_triples_omega=bch combines all Omega pieces (default last = old behavior)"`, then `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py build --thread D1 --worktree W`.

## Done when

`git -C W log -1 --oneline` shows the new commit, `git -C W status --porcelain src` is empty, and `nat.py jobs --thread D1` lists `nat-D1-build-<newhash>`.

## Write

`L/experiment/threads/D1/tasks/D1-3-F/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`): hash, diff stat, build job id, binary path, the exact printed line, and the lines of `GetPerturbativeTriples` before/after. Code changes only in `W/src`.

## If something is off

- BCH_Product signature or the piece order is unclear: implement it as you read it, mark the order "not verified" in RESULT.md (the validation run will test it).
- nat.py build refuses: copy the line into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop.
