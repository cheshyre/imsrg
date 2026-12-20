# Result Q3-15-A

IMSRG(3)-N7 at (6,15), e_small 6 was submitted for B1, B4x14, B5x14, B0 as 2 jobs of 2 runs each (63517656, 63517657, both PENDING, 48:00:00, cpu-2x64); all step-2 checks passed.

## Numbers
- Jobs 63517656 (B1, B4x14) and 63517657 (B5x14, B0): measured from `nat.py jobs --thread Q3` (state PENDING at 2026-12-20T05:09Z).
- Check (a): B1 line + use_HF_reference_in_NAT=true equals the word set of q3-n7t6-xl.runs (B2, (6,15)): True (measured, script).
- Check (b): B4x14 and B5x14 hold NAT_density_file, NAT_density_transform, NAT_density_emax=12; B0 and B1 hold none: True.
- Check (c): both NAT_density_file and NAT_density_transform files exist: True.
- All 4 lines have e3max_imsrg=15; B0 line has basis=HF emax=6 (no emax_imsrg).
- Job scripts: job_000.sh and job_001.sh in /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l5-xl15, 2 runs each, OMP_NUM_THREADS=64; the d1c wrapper appears in job_000.sh (checked via grep; job_001 wrapper not separately confirmed beyond same bundle build).
- Node-hours committed: 2 x 48 h = 96 (assumed from the request).

## Files
- /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/runsets/q3-l5-xl15.runs
- /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-l5-xl15

## Notes
- OMP_STACKSIZE=1G was exported before bundle.
