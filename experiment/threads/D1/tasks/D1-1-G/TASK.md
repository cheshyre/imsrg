# Task D1-1-G: Submit the frozen-NAT (B3) and removed-norm test runs with build e0f6d48

Do this now: `cat /pscratch/sd/h/heinzm/nat-study/builds/e0f6d48/CHECK` (must show `EHF = -104.7160805` and `Core Energy = -142.649636`; if not, stop and report).

Thread D1, cycle 1, task 7. Time: about 10 minutes of your work. Node-hours: 1.5 (cpu-4x32, 01:30:00).

BIN = `/pscratch/sd/h/heinzm/nat-study/builds/e0f6d48/libsci-zen3/imsrg++`
D = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-G`
NAT = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`
COMMON = the common part of every line in `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-B/ref-b12.runs` (everything after the run id, up to but excluding ` emax=`). Copy it verbatim.

## Steps

1. Write `D/fno.runs` (4 lines, COMMON written out in full):
   - `B3_e8_s6 COMMON emax=8 emax_imsrg=6 NAT_frozen=true`
   - `B3_e14_s8 COMMON emax=14 emax_imsrg=8 NAT_frozen=true`
   - `B2n_e8_s6 COMMON emax=8 emax_imsrg=6 use_HF_reference_in_NAT=true`
   - `B2n_e14_s8 COMMON emax=14 emax_imsrg=8 use_HF_reference_in_NAT=true`
2. Submit: `NAT bundle --thread D1 --name fno --layout cpu-4x32 --build BIN --runs D/fno.runs --time 01:30:00`.
3. Check: `NAT jobs --thread D1` and `NAT runs --thread D1 --name fno`.

## Done when

`NAT runs --thread D1 --name fno` lists 4 runs and `NAT jobs --thread D1` shows `nat-D1-fno-000`.

## Write

`D/RESULT.md` (form of `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/framework/templates/RESULT.md`) with the job id. Nothing else outside `D/`.

## If something is off

- CHECK missing or wrong: write it into RESULT.md and stop; submit nothing.
- nat.py refuses: copy the refusal line into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
