Cycle 6, 2026-12-17T23:07Z, started.

Waiting for build 97a9ca8 (KetMap + WriteBinary fixes, job 63384390) to rerun check 2 with Rp2 and check 3 on more lists; lowE3 pending.

Cycle 5, 2026-12-17T23:10Z (closed). Done criteria met: 2 of 5 fully (check 1; check 4 empty list); check 5 for dE/occnat/thesis; check 2 energy in 2 nontrivial cases (F-D2-008); check 3 for no-repeated-orbit lists, 6/7 nontrivial (F-D2-007).
- Done this cycle: unit-ketscan, unit-crash, chk2 read (data/unit-ketscan.csv, unit-crash.txt, chk2.csv); F-D2-007, 008, 009 checked; count3b dE rule fixed (data/count3b-dE.csv, 0 differing triples); chk2b and unit-norep prepared (not submitted, need the new build).
- FOR THE DIRECTOR (F-D2-009, established code defect, effect size untested): the baseline's ThreeBodyStorage_pn::WriteBinary writes 1/8 of the 3-body Omega to scratch; IMSRG(3) observables other than the energy (Rp2, any transformed operator) re-read those pieces. Q3/Q5 IMSRG(3) radii from the baseline build are suspect until D2's rerun measures the size. IMSRG(2) runs are not affected.
- Running: lowE3 63382166 (build 654e758), build 97a9ca8 63384390. dba0388 cancelled (63382230); if its binary appears anyway, it holds 97a9ca8 code and is not used.
- Next: on 97a9ca8 CHECK ok, retarget chk2b + unit-norep to 97a9ca8, add e3-dE4 and nat3-occnat1e-6 reruns, submit; read lowE3 (check 5 E3max).
- Node-hours used: cpu 2.8 of 100 (incl. pending), gpu 0 of 100
