# Task D2-5-AB: Fix the byte count in ThreeBodyStorage_pn::WriteBinary in agents/proj, commit, and start the build

Do this now: `cd /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/proj && git status --short && git log --oneline -2 && sed -n 346,362p src/ThreeBodyStorage_pn.cc`.

Thread D2, cycle 5, task 5 of 5 in this cycle. Time: about 15 minutes of your work. Node-hours: 0.125 (build).

Background: tasks/D2-5-Z/RESULT.md (lead checkout experiment/threads/D2). `WriteBinary` writes `total_dimension` bytes of MatEl, `ReadBinary` reads `total_dimension*sizeof(pnME_type)`, so scratch-written Omega pieces lose 7/8 of their 3-body part when the operator transform re-reads them. The pending build of dba03885 was cancelled by the lead (job 63382230) so that this fix goes into the same build as the KetMap fix. You are the only agent editing this checkout.

## Steps

1. Confirm the checkout is clean and HEAD is dba03885. If not, stop and report.
2. In src/ThreeBodyStorage_pn.cc, ThreeBodyStorage_pn::WriteBinary: change `f.write((char*)&MatEl[0],total_dimension);` to `f.write((char*)&MatEl[0],total_dimension*sizeof(ThreeBodyStorage_pn::pnME_type));`. Change nothing else. Grep the other ThreeBodyStorage_*.cc WriteBinary functions and record in RESULT.md (do not change them) whether they have the same pattern.
3. Commit on the checkout's branch: message "D2: ThreeBodyStorage_pn::WriteBinary writes all bytes of MatEl (Omega scratch round trip)".
4. Start the build: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py build --thread D2 --worktree /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/proj`. Record the job id and the short commit hash (the build directory name).

## Done when

`git log --oneline -1` in agents/proj shows the new commit, and `nat.py jobs --thread D2` lists nat-D2-build-<new hash>.

## Write

`experiment/threads/D2/tasks/D2-5-AB/RESULT.md` in /pscratch/sd/h/heinzm/nat-study/threads/D2/lead, and the one-line code change in agents/proj. Do not commit in the lead checkout.

## If something is off

- nat.py refuses → copy its reason into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
