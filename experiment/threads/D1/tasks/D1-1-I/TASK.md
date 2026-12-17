# Task D1-1-I: Implement reading a density given in another calculation's basis (NAT_density_basis=transform), commit, and submit the build

Do this now: `git -C /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io log -1 --oneline` (must show e0f6d48; your own checkout, edit code only there).

Thread D1, cycle 1, task 9. Time: about 30 minutes of your work. Node-hours: about 0.13 (build job). Do not compile here.

W = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io`
L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`
Read first: `L/experiment/threads/D1/knowledge/nat-construction.md`, sections "Truncation to emax_imsrg and orbit labels" and "Carrying a density back to the HO basis". Existing code: `HFMBPT::ReadDensityMatrix` in `W/src/HFMBPT.cc`.

Goal: an IMSRG density (`compute_obdm=true`, file `<intfile>_OBDM.dat`) lives in the basis of the writing run's `modelspace_imsrg` (NAT or HF orbitals, small-space labels). Its writing run also saves the HO->basis matrix as `<intfile>C.mat` (arma format; `C_HO2NAT` for basis=NAT, `C` for basis=HF; imsrg++.cc ~1820-1830), with rows = HO orbits and columns = basis orbits of the writer's LARGE modelspace (emax of the writer). The reading run must carry it to its own HF basis.

## Steps

1. New parameters in `W/src/Parameters.hh`: `{"NAT_density_transform","none"}` (path of the writer's C.mat) and `{"NAT_density_emax","-1"}` (emax of the writer's large modelspace; -1 = same as this run). Accept `NAT_density_basis=transform`. Plumb both through `SetDensityIO` (extend its signature; update both call sites in imsrg++.cc).
2. In `ReadDensityMatrix`, for `transform`: load T with `T.load(path)` (exit with a message on failure). Build the label map of the writer's large modelspace: if `NAT_density_emax` is -1 or equals this run's emax, the writer's orbit indices equal this run's (check `T.n_rows == T.n_cols == norbits`, else exit with a message); otherwise construct a `ModelSpace` with emax `NAT_density_emax` and this run's reference and valence space (find the right constructor/Init in `W/src/ModelSpace.hh`; check `T.n_rows` equals its number of orbits), and map its orbit indices to this run's by (n,l,j2,tz2) (orbits missing in this run: count and skip).
3. Fill gamma in the writer's large index space from the file by (n,l,j2,tz2) labels via the writer's modelspace (small-space labels are the same labels; orbits absent stay 0). Then rho_HO_writer = T * gamma * T.t(); move rho_HO_writer into this run's HO index set by the label map (rho(a,b) for both a, b mapped); then rho = C.t() * rho * C (this run's HO->HF). Keep the existing HF and HO paths unchanged. Print the same read count and trace lines as the other paths.
4. `git -C W commit -am "NAT: read a density from another calculation's basis (NAT_density_basis=transform, NAT_density_transform, NAT_density_emax)"`, then `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py build --thread D1 --worktree W`.

## Done when

`git -C W log -1 --oneline` shows the new commit, `git -C W status --porcelain src` is empty, and `nat.py jobs --thread D1` lists `nat-D1-build-<newhash>`.

## Write

`L/experiment/threads/D1/tasks/D1-1-I/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`): hash, binary path, job id, diff stat, and in Notes which ModelSpace constructor you used. Code changes only in `W/src`. Any cout format change must be restored afterwards.

## If something is off

- No usable ModelSpace constructor for step 2's second case: implement only the same-emax case, make the other case exit with a clear message, and say so in RESULT.md.
- nat.py build refuses: copy the line into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
