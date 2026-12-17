# Task D1-2-A: Submit the density-transform test runs (set xform) with build a1e4b71, held until its build job finishes

Do this now: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread D1` (find job 63361240, nat-D1-build-a1e4b71; note its state).

Thread D1, cycle 2, task 1 of 2. Time: about 10 minutes of your work. Node-hours: 1.0 (cpu-4x32, 01:00:00).

BIN = `/pscratch/sd/h/heinzm/nat-study/builds/a1e4b71/libsci-zen3/imsrg++`
D = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-2-A`
W8 = `/pscratch/sd/h/heinzm/nat-study/runs/D1/t5-write/W_B1_e8_s6`
NAT = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`
COMMON = the common part of every line in `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-B/ref-b12.runs` (everything after the run id, up to but excluding ` emax=`). Copy it verbatim.
XF = `NAT_density_file=W8/W_B1_e8_s6_Rank0_MP2_OBDM.dat NAT_density_basis=transform NAT_density_transform=W8/W_B1_e8_s6_Rank0_C_HO2HF.mat` (W8 written out in full; check both files exist with `ls`).

## Steps

1. Write `D/xform.runs` (4 lines, COMMON and XF written out in full):
   - `X_B1_e8_s6 COMMON emax=8 emax_imsrg=6 XF`
   - `X_B2_e8_s6 COMMON emax=8 emax_imsrg=6 use_HF_reference_in_NAT=true XF`
   - `X_B1_e10_s6 COMMON emax=10 emax_imsrg=6 XF NAT_density_emax=8`
   - `O_B1_e8_s6 COMMON emax=8 emax_imsrg=6 compute_obdm=true write_omega=true`
2. If job 63361240 is still PENDING or RUNNING: `NAT bundle --thread D1 --name xform --layout cpu-4x32 --build BIN --runs D/xform.runs --time 01:00:00 --after 63361240`. If it is COMPLETED: first `cat /pscratch/sd/h/heinzm/nat-study/builds/a1e4b71/CHECK` (must show `EHF = -104.7160805` and `Core Energy = -142.649636`), then the same command without `--after`.
3. Check: `NAT jobs --thread D1` and `NAT runs --thread D1 --name xform`.

## Done when

`NAT runs --thread D1 --name xform` lists 4 runs and `NAT jobs --thread D1` shows `nat-D1-xform-000`.

## Write

`D/RESULT.md` (form of `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/framework/templates/RESULT.md`) with the job id and the state of 63361240 at submission. Nothing else outside `D/`.

## If something is off

- Build job 63361240 FAILED or CANCELLED, or CHECK wrong: write it into RESULT.md and stop; submit nothing.
- nat.py refuses (for example `--after`): copy the refusal line into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
