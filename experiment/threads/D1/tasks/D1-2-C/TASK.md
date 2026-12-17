# Task D1-2-C: Carry occ_nat into the truncated IMSRG modelspace behind a new parameter NAT_occ_imsrg, print it, commit, and submit the build

Do this now: `git -C /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io log -1 --oneline` (must show a1e4b710; your own checkout, edit code only there).

Thread D1, cycle 2, task 3. Time: about 25 minutes of your work. Node-hours: about 0.13 (build job). Do not compile here.

W = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io`
L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`
Background: `L/experiment/threads/D1/tasks/D1-2-B/RESULT.md`, sections 2 and 4. In `W/src/imsrg++.cc` around lines 928-960, `modelspace_imsrg.Init(...)` and `SetReference(hole_map)` rebuild the orbits of the truncated space, so `occ_nat` falls back to the 0/1 occupation; only `occ` is carried over (hole_map).

## Steps

1. `W/src/Parameters.hh`: add `{"NAT_occ_imsrg","false"}` next to the other NAT_ string parameters (or to the bool list if that is where `use_HF_reference_in_NAT` lives; follow its pattern). Read it in `W/src/imsrg++.cc` the same way `use_HF_reference_in_NAT` is read.
2. In `W/src/imsrg++.cc`, directly after `modelspace_imsrg.SetReference( hole_map );` (inside the truncation block), only if `NAT_occ_imsrg` is true: for each `i_new` in `modelspace_imsrg.all_orbits`, find `i_old` by (n,l,j2,tz2) as in the hole_map loop and set `modelspace_imsrg.GetOrbit(i_new).occ_nat = modelspace.GetOrbit(i_old).occ_nat;`. Then print one line per orbit: `occ_nat_imsrg n l j2 tz2 occ occ_nat` (occ_nat with std::setprecision(10); restore the stream state afterwards, e.g. save and restore `std::cout.flags()` and precision).
3. Same place, same flag: if `OccNat3Cut > 0` (read the existing variable used for `SetOccNat3Cut`; find it with grep), call `modelspace_imsrg.SetOccNat3Cut(OccNat3Cut)` and print `OccNat3Cut_imsrg kept <ns[0]> of <ns[1]>` from `modelspace_imsrg.CountThreeBodyStatesInsideCut()` (check its return type in `W/src/ModelSpace.hh` and adapt). With the flag false nothing changes, not even output.
4. `git -C W commit -am "NAT: carry occ_nat into the truncated IMSRG modelspace (NAT_occ_imsrg), print it"`, then `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py build --thread D1 --worktree W`.

## Done when

`git -C W log -1 --oneline` shows the new commit, `git -C W status --porcelain src` is empty, and `nat.py jobs --thread D1` lists `nat-D1-build-<newhash>`.

## Write

`L/experiment/threads/D1/tasks/D1-2-C/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`): hash, binary path, job id, diff stat, the exact names of the printed lines. Code changes only in `W/src`.

## If something is off

- `CountThreeBodyStatesInsideCut` not callable on modelspace_imsrg or unclear: skip step 3, say so in RESULT.md, still do steps 1, 2, 4.
- nat.py build refuses: copy the line into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
