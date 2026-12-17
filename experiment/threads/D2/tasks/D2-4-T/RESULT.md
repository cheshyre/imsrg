# Result D2-4-T

The most likely cause of the comm331ss out_of_range crash is `KetMap.at(...)` in ThreeBodyChannel::GetLocalIndex (src/ThreeBodyChannel.cc:49), because KetMap is a vector sized only up to 2*(last participating ket index)+1, so a ket absent from the kept list can index past its end. This is from reading code only (not verified); the gdb job nat-D2-unit-crash (63382190) was submitted and has not run yet.

## Reasoning (source read: /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/unittest/src, build 628d4c09)
- Message "__n (which is 190) >= this->size() (which is 179)" is a std::vector::at (measured, runs/D2/unit-e3scan/ref_e2_E4_k50.log tail: crash right after comm330ss PASS, rc=134).
- ThreeBodyChannel.cc:19-20 (Initialize): KetMap is grown lazily with `KetMap.resize(2*iket3+1,-1)` only when a participating ket is found. Size 179 = 2*89+1 fits (derived: last participating ket index 89). It is not sized to Kets3.size().
- ThreeBodyChannel.cc:49: `KetMap.at(modelspace->GetKet3Index(p,q,r,Jpq))` throws when the global ket index (190) is beyond that size.
- ModelSpace.cc:1497 (Setup3bKets) drops kept-list-excluded triples and numbers Kets3 densely. With a kept list and e3max=4 < 3*emax_3body, the highest-index kets in a channel may all be absent, so KetMap ends early. Without a list, or with e3max high enough, the last ket of every channel is present and requests do not overshoot (consistent with no crash at e3max=6 and for runs/D2/part; not verified).
- The guards added in ThreeBodyStorage.cc:246 and Commutator.cc:6301 cover the kept check, but a ket that passes IsThreeBodyTripleKept yet sits in another channel's range is not covered; the lookup also uses Ket3IndexLookup.at (ModelSpace.hh:434), which would give a map error, not the vector one, so the vector is the culprit.

## Smallest fix (in words, no code edited)
In GetLocalIndex, return a "not present" value (or have the caller skip) when the global index is >= KetMap.size() or KetMap[idx] is -1; alternatively, after the loop in Initialize, resize KetMap to modelspace->Kets3.size() with -1 fill.

## Evidence
- /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-crash/run_gdb.sh, job 63382190 listed by `nat.py jobs --thread D2` as PENDING (measured). gdb.log to be read next cycle for the call stack and to confirm the caller.

## Notes
- Candidate not confirmed; the Initialize resize logic is original-code behavior, the trigger by kept list is inferred.
