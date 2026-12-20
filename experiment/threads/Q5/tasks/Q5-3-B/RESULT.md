Not done: stopped at step 1 because the 48Ca e_dens 12 run's job.sh does not match the card's "1/4 of a GPU node", so its node-hour cost is ambiguous (0.5 vs 0.25 of a node differ by a factor 2).

Task Q5-3-B. Done check: fail (tool and tables not changed; cost_summary.md not written).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| Wall time, Ca48 EM1820 B0 ebig12 edens12, rc 0 | 13:28:06 = 48486 s | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q2/d12ca48/Ca48_EM1820_B0_ebig12_edens12/time.txt |
| Peak RSS | 60187700 kB (57.4 GiB) | measured | same time.txt |
| Request in job.sh | srun -n1 -c64 --gpus=2 (job.inner.sh: OMP_NUM_THREADS=32, no layout header) | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q2/d12ca48/job.sh, job.inner.sh |
| Reference: gpu-shared-1x16 (1/4 node) request | srun -n1 -c32 --gpus=1 | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q1/hard10gpu/job_000.sh |
| Node-hours if 1/4 (card) | 3.37 | derived (48486/3600*0.25) | as above |
| Node-hours if 1/2 (job.sh request) | 6.74 | derived (48486/3600*0.5) | as above |

Jobs submitted: none.
Files written: this file only.

Not done or not verified: steps 1 to 4 (density row, b45 and nat12 rows, tool run and diff, cost_summary.md). The b45 job scripts (layout cpu-4x32, 4 runs side by side) and nat12 (same) do have layouts; I did not process them.

Notes: job.sh of the Q2 48Ca e_dens 12 run requests 64 cpus and 2 GPUs (half a GPU node), not one gpu_shared slot; there is also no "layout" header, so the tool's find_job/share_of cannot read it.

Next: lead decides the share for this run (0.25 per card or 0.5 per job.sh); then rerun this card with that stated.
