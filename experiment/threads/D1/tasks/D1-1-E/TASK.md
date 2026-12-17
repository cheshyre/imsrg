# Task D1-1-E: Implement frozen natural orbitals and the removed-norm printout, commit, and submit the build

Do this now: `git -C /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io log -1 --oneline` (must show e8c2cef; your own checkout, edit code only there).

Thread D1, cycle 1, task 5. Time: about 30 minutes of your work. Node-hours: about 0.13 (build job). Do not compile here; the build job compiles.

W = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io`
L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`
Background (read first, 5 minutes): `L/experiment/threads/D1/knowledge/nat-construction.md`, sections "Diagonalization and ordering" and "Hybrid (HF occupied)".

## Steps

1. Parameter `{"NAT_frozen","false"}` in `W/src/Parameters.hh` next to the NAT_* parameters, with a comment ("frozen natural orbitals: keep HF hole orbitals, diagonalize only the particle-particle block of the MP2 density"). Read it in `W/src/imsrg++.cc` and pass it with a new setter `hf.SetFrozenNAT(bool)` before both `GetNaturalOrbitals()` calls (next to `SetDensityIO`).
2. In `HFMBPT::DiagonalizeRho` (`W/src/HFMBPT.cc`), if frozen: per one-body channel split `orbvec` into HF holes (orbits in `HartreeFock::modelspace->holes`, i.e. `occ > 0`) and particles. Exit with a clear message if the holes are not the first entries of `orbvec` (lowest index). Set `C_HF2NAT` hole columns to unit vectors and `Occ(h) = rho(h,h)`; diagonalize `rho` restricted to the particle indices with `eig_sym`, put the eigenvectors (descending eigenvalue) into the particle columns and the eigenvalues into `Occ`. Leave the non-frozen path byte-for-byte unchanged. After the loop print `FrozenNAT: max |C_HF2NAT(h,h)-1| over holes = <value>`.
3. Removed norm (charter item 5): in `UseHFForHoleStates` and `UseHFForHoleAndValenceStates`, at the renormalization step (where `ii_overlap` is computed, knowledge file: HFMBPT.cc ~1011-1016 and ~1250-1255), print one line per non-replaced orbit: `HybridRemovedNorm: n l j2 tz2 removed=<1-ii_overlap>` (scientific, 10 digits), and at the end `HybridRemovedNorm: max=<value>`. Printing only; no numerical change.
4. `git -C W add -A src && git -C W commit -m "NAT: frozen natural orbitals (NAT_frozen), print removed norm in hybrid orthogonalization"`, then `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py build --thread D1 --worktree W`. Record the commit hash and binary path.

## Done when

`git -C W log -1 --oneline` shows the new commit, `git -C W status --porcelain src` is empty, and `nat.py jobs --thread D1` lists `nat-D1-build-<hash>`.

## Write

`L/experiment/threads/D1/tasks/D1-1-E/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`): hash, binary path, job id, `git -C W show --stat HEAD`. Code changes only in `W/src`.

## If something is off

- Holes not first in a channel's orbvec in your reading of the code: implement with an explicit index list instead of assuming order, and note it.
- nat.py build refuses: copy the line into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
