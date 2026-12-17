Done: NAT_occ_imsrg added in commit a5f15448 and build job 63362817 submitted (not yet finished, binary not verified).

Task D1-2-C. Done check: pass (git log -1 shows a5f15448; `git status --porcelain src` empty; nat.py jobs lists the build job, job PENDING at check time).

| What | Value | Kind | Source file |
|---|---|---|---|
| Commit | a5f15448 | measured | git -C W log -1 |
| Binary path (once built) | /pscratch/sd/h/heinzm/nat-study/builds/a5f1544/libsci-zen3/imsrg++ | measured (nat.py output) | nat.py build stdout |
| Build job id | 63362817 | measured | nat.py build stdout |
| Diff stat | Parameters.hh +1, imsrg++.cc +24 | measured | git diff --stat |
| Printed lines | `occ_nat_imsrg n l j2 tz2 occ occ_nat` (one per orbit, occ_nat with setprecision(10)); `OccNat3Cut_imsrg kept <ns[0]> of <ns[1]>` (only if OccNat3Cut>0) | measured | W/src/imsrg++.cc |

Jobs submitted: 63362817 (nat-D1-build-a5f1544).
Files written: W/src/Parameters.hh, W/src/imsrg++.cc (W = /pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io), this RESULT.md.

Not done or not verified: build completion and CHECK values; the program output of the new lines.

Notes: nat.py jobs lists 63362817 nat-D1-build-a5f1544 PENDING (measured). Flag read like use_HF_reference_in_NAT; CountThreeBodyStatesInsideCut returns std::array<size_t,2>.

Next: wait for the build CHECK, then run a truncated-IMSRG test with NAT_occ_imsrg=true.
