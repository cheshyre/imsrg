# Task D1-1-B: Submit the baseline B1/B2 reference runs for test T5

Do this now: write the runs file `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-B/ref-b12.runs`.

Thread D1, cycle 1, task 2 of 3 in this cycle. Time: about 15 minutes of your work. Node-hours: 1.5 (cpu-4x32, 01:30:00).

## Steps

1. Write `ref-b12.runs` with exactly these 4 lines (format `<run_id> <imsrg++ arguments>`; the common part is `COMMON` below, write it out in full on every line):
   - `B1_e8_s6 COMMON emax=8 emax_imsrg=6`
   - `B2_e8_s6 COMMON emax=8 emax_imsrg=6 use_HF_reference_in_NAT=true`
   - `B1_e14_s8 COMMON emax=14 emax_imsrg=8`
   - `B2_e14_s8 COMMON emax=14 emax_imsrg=8 use_HF_reference_in_NAT=true`

   COMMON = `2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16 3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin 3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 no2b_precision=single e3max=24 A=16 reference=O16 valence_space=O16 method=magnus basis=NAT Operators=Rp2,Rn2,R2_p1,R2_n1`
2. Submit: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread D1 --name ref-b12 --layout cpu-4x32 --build baseline --runs /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-B/ref-b12.runs --time 01:30:00`
3. Check: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread D1` and `... runs --thread D1 --name ref-b12`.

## Done when

`nat.py runs --thread D1 --name ref-b12` lists 4 runs and `nat.py jobs --thread D1` shows one job for ref-b12 (pending or running).

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-B/RESULT.md` (form of `experiment/framework/templates/RESULT.md`), with the job id. Nothing else outside `tasks/D1-1-B/`.

## If something is off

- nat.py refuses: copy the refusal line into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
