# Task D2-5-AA: Write the run list chk2b (check 2 with real three-body flow, incl. e3max < 3*emax_3body) and, only if build dba0388 passed, submit it

Do this now: read data/chk2-runs.txt and data/lowE3-runs.txt in /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2 (format templates), then `cat /pscratch/sd/h/heinzm/nat-study/builds/dba0388/CHECK`.

Thread D2, cycle 5, task 4 of 4 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.75 (cpu-16x8, 00:45:00) if submitted.

Background: findings/F-D2-008.md. In chk2 only eps with real three-body flow (||Eta_3|| > 0 in the flow output) test anything: dE4 and occnat1e-6 at emax 3. thesis = occnat lists for 16O (no valence orbits), so thesis gets no own runs. lowE3 uses only trivial eps (dE2, 1e-4).

## Steps

1. Write data/chk2b-runs.txt with 8 s/j pairs (16 runs), same base arguments as chk2 (Minnesota, 16O, magnus, IMSRG3 N7, Operators=Rp2, threebody_cut_write=kept.txt); s-* storage, j-* the same plus threebody_projection=true. Pairs: `b-e3-dE3` (emax 3, emax_3body_imsrg 3, dE eps 3), `b-e3-dE6` (dE eps 6), `b-nat3-occnat1e-5` (as chk2 nat3 runs, occnat eps 1e-5), `b-nat3-occnat1e-7`, then e3max < 3*emax_3body: `b-l-e3-dE4` (emax 3, emax_3body_imsrg 3, e3max_imsrg 6, dE 4), `b-l-nat3-occnat1e-6` (same with occnat 1e-6, natural-orbital settings as lowE3's nat3 runs), `b-l-e4-dE4` (emax 4, emax_3body_imsrg 3, e3max_imsrg 6, dE 4), `b-l-nat4-occnat1e-6` (emax 4 analogue of lowE3's nat4 runs, occnat 1e-6).
2. Header comment line: purpose, build dba0388, which eps were chosen and why.
3. Only if builds/dba0388/CHECK exists and reports success: submit `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread D2 --name chk2b --layout cpu-16x8 --build /pscratch/sd/h/heinzm/nat-study/builds/dba0388/libsci-zen3/imsrg++ --runs <abs path of data/chk2b-runs.txt> --time 00:45:00`. Otherwise do not submit and say so in RESULT.md.

## Done when

data/chk2b-runs.txt has 16 run lines, and either `nat.py jobs --thread D2` lists nat-D2-chk2b-000 or RESULT.md says the build was not ready.

## Write

`experiment/threads/D2/tasks/D2-5-AA/RESULT.md`, `experiment/threads/D2/data/chk2b-runs.txt`. Nothing else. Do not commit. Do not edit code.

## If something is off

- nat.py refuses → copy its reason into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
