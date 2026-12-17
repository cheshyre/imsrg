# Task D1-1-D: Submit the T5 write and read-back bundles with build e8c2cef

Do this now: `cat /pscratch/sd/h/heinzm/nat-study/builds/e8c2cef/CHECK` (must show `EHF = -104.7160805` and `Core Energy = -142.649636`; if not, stop and report).

Thread D1, cycle 1 or 2, task 4. Time: about 15 minutes of your work. Node-hours: 3.0 (two cpu-4x32 jobs, 01:30:00 each).

BIN = `/pscratch/sd/h/heinzm/nat-study/builds/e8c2cef/libsci-zen3/imsrg++`
D = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-D`
NAT = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`
COMMON = the common part of every line in `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-B/ref-b12.runs` (everything after the run id, up to but excluding ` emax=`). Copy it verbatim.

## Steps

1. Write `D/t5-write.runs` (4 lines, COMMON written out in full):
   - `W_B1_e8_s6 COMMON emax=8 emax_imsrg=6 NAT_write_density=true`
   - `W_B2_e8_s6 COMMON emax=8 emax_imsrg=6 use_HF_reference_in_NAT=true NAT_write_density=true`
   - `W_B1_e14_s8 COMMON emax=14 emax_imsrg=8 NAT_write_density=true`
   - `W_B2_e14_s8 COMMON emax=14 emax_imsrg=8 use_HF_reference_in_NAT=true NAT_write_density=true`
2. Submit: `NAT bundle --thread D1 --name t5-write --layout cpu-4x32 --build BIN --runs D/t5-write.runs --time 01:30:00`. Note the job id J.
3. Write `D/t5-read.runs` (4 lines), with R8 = `/pscratch/sd/h/heinzm/nat-study/runs/D1/t5-write/W_B1_e8_s6/W_B1_e8_s6_MP2_OBDM.dat` and R14 = `/pscratch/sd/h/heinzm/nat-study/runs/D1/t5-write/W_B1_e14_s8/W_B1_e14_s8_MP2_OBDM.dat`:
   - `R_B1_e8_s6 COMMON emax=8 emax_imsrg=6 NAT_density_file=R8 NAT_density_basis=HF`
   - `R_B2_e8_s6 COMMON emax=8 emax_imsrg=6 use_HF_reference_in_NAT=true NAT_density_file=R8 NAT_density_basis=HF`
   - `R_B1_e14_s8 COMMON emax=14 emax_imsrg=8 NAT_density_file=R14 NAT_density_basis=HF`
   - `R_B2_e14_s8 COMMON emax=14 emax_imsrg=8 use_HF_reference_in_NAT=true NAT_density_file=R14 NAT_density_basis=HF`
4. Submit with dependency: `NAT bundle --thread D1 --name t5-read --layout cpu-4x32 --build BIN --runs D/t5-read.runs --time 01:30:00 --after J`.
5. Check: `NAT jobs --thread D1` shows both jobs.

## Done when

`NAT jobs --thread D1` lists `nat-D1-t5-write-000` and `nat-D1-t5-read-000` (pending or running), and `NAT runs --thread D1 --name t5-read` lists 4 runs.

## Write

`D/RESULT.md` (form of `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/framework/templates/RESULT.md`) with both job ids. Nothing else outside `D/`.

## If something is off

- CHECK missing or wrong values: write that into RESULT.md and stop; submit nothing.
- nat.py refuses: copy the refusal line into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
