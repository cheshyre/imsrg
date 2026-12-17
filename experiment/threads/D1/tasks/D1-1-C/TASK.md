# Task D1-1-C: Implement writing and reading of the MP2 density for natural orbitals, commit, and submit the build

Do this now: `git -C /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io status` (your own checkout, branch nat-experiment/D1.density-io; edit code only there).

Thread D1, cycle 1, task 3 of 3 in this cycle. Time: about 30 minutes of your work. Node-hours: about 0.25 (build job, cpu shared 32 cores, 1 h limit). Do not compile here; the build job compiles.

W = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io`
L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`

## Steps

1. Add three parameters with defaults to `W/src/Parameters.hh` next to `use_HF_reference_in_NAT` (line ~114): `{"NAT_write_density","false"}`, `{"NAT_density_file","none"}`, `{"NAT_density_basis","HF"}`, each with a one-line comment.
2. In `W/src/HFMBPT.hh` and `.cc` add members `bool write_density=false; std::string density_file_out, density_file_in="none", density_basis="HF";` and a setter `SetDensityIO(bool write, std::string outfile, std::string infile, std::string basis)`. In `HFMBPT::GetNaturalOrbitals` (src/HFMBPT.cc:36): if `density_file_in != "none"`, call a new `ReadDensityMatrix(density_file_in)` instead of `GetDensityMatrix()`; else call `GetDensityMatrix()` and, if `write_density`, call `imsrg_util::WriteOneBodyDensityMatrix(*HartreeFock::modelspace, rho, density_file_out + "_MP2_OBDM.dat")` and `C.save(density_file_out + "_C_HO2HF.mat")`. Leave everything after (DiagonalizeRho, ordering, hybrid) unchanged.
3. `ReadDensityMatrix(path)`: `rho.zeros()`; skip lines starting with `#`; parse `i j l j2 tz2 n_i n_j gamma`; find orbit indices by quantum numbers via the ModelSpace lookup (check the exact function name in `src/ModelSpace.hh`, e.g. `GetOrbitIndex(n,l,j2,tz2)`), ignoring the file's i,j; skip (with a printed count) entries whose orbits are not in this modelspace; set rho(a,b)=rho(b,a)=gamma. If `density_basis=="HO"`: `rho = C.t() * rho * C`. Print the trace `sum_i rho(i,i)*(j2_i+1)` (should be A) and the number of entries read. Exit with a clear message if the file cannot be opened or the basis is neither HF nor HO.
4. In `W/src/imsrg++.cc` read the three parameters near line 139 and call `hf.SetDensityIO(NAT_write_density, intfile, NAT_density_file, NAT_density_basis)` before both `hf.GetNaturalOrbitals()` calls (lines ~611 and ~624). Do not touch `imsrg++_mf.cc` or `imsrg++_3n_combine.cc`.
5. `git -C W add -A src && git -C W commit -m "NAT: write MP2 density, read density for natural orbitals (NAT_write_density, NAT_density_file, NAT_density_basis)"`, then `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py build --thread D1 --worktree W`. Record the commit hash and the printed binary path.

## Done when

`git -C W log -1 --oneline` shows the commit, `git -C W status --porcelain src` is empty, and `nat.py jobs --thread D1` lists a `build-<hash>` job.

## Write

`L/experiment/threads/D1/tasks/D1-1-C/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`): commit hash, binary path, job id, and the diff stat (`git -C W show --stat HEAD`). Code changes only in `W/src`.

## If something is off

- `imsrg_util` not visible in HFMBPT.cc: add `#include "imsrg_util.hh"`.
- nat.py build refuses: copy the line into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
