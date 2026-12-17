# Task D1-2-D: Submit the density-transform runs (set xform) and the occupation-cut runs (set dset) with build a5f1544

Do this now: `cat /pscratch/sd/h/heinzm/nat-study/builds/a5f1544/CHECK` (must show `EHF = -104.7160805` and `Core Energy = -142.649636`; if missing or different, stop and report).

Thread D1, task 4 of cycle 2 (dispatched when build job 63362817 has finished). Time: about 15 minutes of your work. Node-hours: 2.0 (2 jobs, cpu-4x32, 01:00:00 each).

BIN = `/pscratch/sd/h/heinzm/nat-study/builds/a5f1544/libsci-zen3/imsrg++`
D = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-2-D`
A = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-2-A/xform.runs` (4 lines, already written; read only)
NAT = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`
COMMON = the common part of every line in `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-B/ref-b12.runs` (everything after the run id, up to but excluding ` emax=`), but WITHOUT the `Operators=...` token. Copy the rest verbatim.
I3 = `emax=8 emax_imsrg=4 emax_3body_imsrg=2 e3max_imsrg=6 IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO eta_criterion=1e-3 ds_0=0.01`
F = `NAT_density_file=/pscratch/sd/h/heinzm/nat-study/runs/D1/t5-write/W_B1_e8_s6/W_B1_e8_s6_Rank0_MP2_OBDM.dat NAT_density_basis=HF`

## Steps

1. `cp A D/xform.runs`. Submit: `NAT bundle --thread D1 --name xform --layout cpu-4x32 --build BIN --runs D/xform.runs --time 01:00:00`.
2. Write `D/dset.runs` (4 lines, COMMON, I3 and F written out in full):
   - `D0_e8_s4 COMMON I3 OccNat3Cut=1e-5`
   - `D1_e8_s4 COMMON I3 OccNat3Cut=1e-5 NAT_occ_imsrg=true`
   - `D2_e8_s4 COMMON I3 OccNat3Cut=1e-5 NAT_occ_imsrg=true F`
   - `D3_e8_s4 COMMON I3 OccNat3Cut=-1 NAT_occ_imsrg=true`
3. Submit: `NAT bundle --thread D1 --name dset --layout cpu-4x32 --build BIN --runs D/dset.runs --time 01:00:00`.
4. Check: `NAT jobs --thread D1`, `NAT runs --thread D1 --name xform`, `NAT runs --thread D1 --name dset`.

## Done when

`NAT runs` lists 4 runs for each of xform and dset, and `NAT jobs --thread D1` shows `nat-D1-xform-000` and `nat-D1-dset-000`.

## Write

`D/RESULT.md` (form of `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/framework/templates/RESULT.md`) with both job ids. Nothing else outside `D/`.

## If something is off

- CHECK missing or wrong: write it into RESULT.md and stop; submit nothing.
- nat.py refuses: copy the refusal line into RESULT.md and stop that submission (the other may still go).
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
