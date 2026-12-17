# Result D2-4-V

KetMap is now resized to Kets3.size() at the end of ThreeBodyChannel::Initialize, committed as dba03885 in agents/proj, and build job 63382230 (build dba0388) was submitted; it was PENDING when I looked and the build is not verified.

## Evidence
- Change (measured, `git diff HEAD~1 --stat`): src/ThreeBodyChannel.cc, 1 insertion: `if (KetMap.size() < modelspace->Kets3.size()) KetMap.resize(modelspace->Kets3.size(), -1);` after the loop. Member name Kets3 confirmed (ModelSpace.hh:297). Checkout was clean, HEAD was 654e7585 before the commit.
- `git log -1`: dba03885 "D2: ThreeBodyChannel KetMap sized to all 3-body kets (kept-list out_of_range)".
- nat.py build: job 63382230, binary will be /pscratch/sd/h/heinzm/nat-study/builds/dba0388/libsci-zen3/imsrg++, usable when builds/dba0388/CHECK shows the reference values.

## Callers of the 3-body ThreeBodyChannel::GetLocalIndex(p,q,r,Jpq) (measured by grep and reading)
- src/ThreeBodyStorage.cc:272: handles -1 (`if (index == size_t(-1)) continue;`).
- src/Operator.cc:899 (ibra_old) and :904 (iket_old): do NOT check for -1; the value goes straight into GetME_pn_ch. Not changed. With the fix, a missing ket now gives size_t(-1) here instead of throwing; this would be an out-of-range access if reached (not tested).
- Other GetLocalIndex hits are the two-body or ThreeLeg classes, not relevant.

## Notes
- Note that the old code threw on out-of-range indices but returned -1 for in-range absent kets, so the ThreeBodyStorage.cc check was only effective for the latter.
