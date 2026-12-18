# Task D2-9-AK: Merge D1's product commit a5f1544 into D2.unittest, build it, and queue the regression set prodreg behind the build

Do this now: `cd /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest && git status --short && git log --oneline -1` (expected: clean, cc3c88b).

Thread D2, cycle 9, task 1 of 2 in this cycle. Time: about 25 minutes of your work. Node-hours: 0.125 (build) + about 0.35 (prodreg, cpu-8x16, 00:20:00).

Background: Q3 needs one binary with D1's natural-orbital features (read density, B2, NAT_occ_imsrg) and D2's storage-level cut. D2's parameters: /pscratch/sd/h/heinzm/nat-study/products/D2/USAGE.md; D1's: /pscratch/sd/h/heinzm/nat-study/products/D1/USAGE.md.

## Steps

1. In agents/unittest (branch stays as it is): `git merge --no-ff a5f1544 -m "D2: merge D1 product a5f1544 (NAT density read/write, hybrid, frozen, NAT_occ_imsrg)" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"`. Resolve conflicts by keeping both sides. In src/imsrg++.cc, D1's NAT_occ_imsrg block must come directly after `modelspace_imsrg.SetReference( hole_map );` and before `apply_threebody_cut();`. Change nothing else. Do not compile here.
2. Check the result: `git diff HEAD^1 HEAD -- src` contains exactly D1's additions and `git diff HEAD^2 HEAD -- src` exactly D2's; no conflict markers in src. All parameters of both sides are present in src/Parameters.hh, in the map of the right type (a string parameter in the double map broke an earlier build).
3. Build: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py build --thread D2 --worktree /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest`. Note the job id and the build path.
4. Write data/prodreg-runs.txt (format of data/real4-runs.txt; one line per run: name, arguments). RL = the arguments of /pscratch/sd/h/heinzm/nat-study/runs/D1/dset/D3_e8_s4/args.txt without `intfile`, `flowfile` and `OccNat3Cut=-1`, with `scratch=AUTO`, plus `Operators=Rp2`. CUT = `threebody_cut=occnat threebody_cut_eps=1e-5 threebody_cut_write=kept.txt`.
   - `g-D1`: RL OccNat3Cut=1e-5
   - `g-none`: RL
   - `g-s-occ`: RL CUT
   - `g-j-occ`: RL CUT threebody_projection=true
   - `g-s-occ-read`: RL CUT plus the two NAT_density_* arguments of runs/D1/dset/D2_e8_s4/args.txt
   - `g-s-occ-B2`: RL CUT use_HF_reference_in_NAT=true
   - `g-j-occ-B2`: RL CUT use_HF_reference_in_NAT=true threebody_projection=true
   - `g-mn-e3-none`: the arguments of f-e3-none in data/fix9-runs.txt
5. Queue it behind the build: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread D2 --name prodreg --layout cpu-8x16 --build <build path>/libsci-zen3/imsrg++ --runs <absolute path of data/prodreg-runs.txt> --time 00:20:00 --after <build job id>`.

## Done when

`nat.py jobs --thread D2` lists the build and prodreg, `nat.py runs --thread D2 --name prodreg` lists 8 runs, and agents/unittest is clean at the merge commit.

## Write

`tasks/D2-9-AK/RESULT.md` (form: experiment/framework/templates/RESULT.md) and data/prodreg-runs.txt, both under /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2. Put the merge commit, the job ids and the list of resolved conflicts into RESULT.md. Commit only the merge, in agents/unittest. Never push.

## If something is off

- A conflict where keeping both sides is not obviously right → `git merge --abort`, describe it in RESULT.md, stop.
- bundle refuses because the binary does not exist yet → write prodreg as one script and submit it with `nat.py submit ... --after <build job id>`; take the form of runs/D2/unit-proj2/run_unit.sh and runs/D2/fix9/job_000.sh. Say so in RESULT.md.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
