# Decisions (prep session 3: queue)

All times UTC. Session started 2026-12-15 14:06 UTC on login19.

| When (UTC) | Decision | Reason |
| --- | --- | --- |
| 12-15 14:06 | Measurement window 12-15 14:06 to 12-16 12:00 (22 h). | Rule 1: 24 h or until 12:00 UTC on 12-16, whichever is first. |
| 12-15 14:06 | All timestamps in data files are UTC (`TZ=UTC` is set for every Slurm call). | Slurm prints local Pacific time by default; mixing zones near a maintenance is error prone. |
| 12-15 14:08 | Build with `module load cmake/3.30.2` and a small Boost config shim (`tools/queue/boost-shim`). | System cmake is 3.28; Perlmutter has Boost 1.66 headers in /usr/include but no BoostConfig.cmake, and src/CMakeLists.txt forces config mode (CMP0167 NEW). Branch nat-experiment/prep-cpu does not exist on origin, so its recipe was not available. |
| 12-15 14:10 | Probe grid per round: debug, debug_preempt, regular (full node), shared, preempt; cpu and gpu; 10 min, 1 h, 6 h, 12 h; `--time-min=2:00:00` variants for 6 h and 12 h. Preempt only at 6 h and 12 h. | preempt requires >= 2 h requested. interactive / shared_interactive / jupyter accept only salloc, so they are not batch probes. premium is forbidden (rule 4). overrun / shared_overrun are only for exhausted allocations; tested once with --test-only (mechanics). |
| 12-15 14:10 | Shared probe size: CPU `-n 1 -c 32 --mem 30G` (16 physical cores, 1/8 node); GPU `-n 1 -c 32 --gpus 1` (smallest GPU shared slot, 1/4 node). | Lower end of class S (16-32 cores, < 30 GB). |
| 12-15 14:10 | A probe whose limit (or --time-min) would end after 12-16 14:00 is not submitted; only `sbatch --test-only` is recorded. 24 h and 48 h requests always estimate-only. | Such jobs cannot start before the maintenance (rule 1). Submitting them would only hold pending slots. |
| 12-15 14:10 | Probes still pending after 6 h, and all probes pending at 12:00 on 12-16, are cancelled by `collect.py` (name-checked `scancel -n`). | Step 4 and rule 4/5. |
| 12-15 14:10 | Each sampler run makes 3 controller calls (squeue all, sinfo, squeue --start --me) spaced 60 s apart, plus one sacct. | Rule 4: no polling more often than once a minute. |
| 12-15 14:13 | NERSC's queue-wait numbers are served by an Iris GraphQL query (`QueueWaitTimesQuery`, behind the "Queue Wait Times" page). A direct call to it was blocked by this session's permission policy, so the hourly snapshot saves the public status API (`api.nersc.gov/api/v1.2/status`, `.../outages/planned`, `.../notes`) and the status page HTML only. | Comparison with NERSC's own wait data is therefore limited; see REPORT.md. |
| 12-15 14:13 | Background work runs from scrontab (cron QOS): sampler every 30 min, probe rounds at 17:12, 20:12, 23:12, 02:12, 05:12, 08:12, 11:12, NERSC snapshot hourly. Our entries sit between `# BEGIN prep-q` / `# END prep-q` and are merged with any other entries. | Survives loss of this session; leaves other sessions' entries alone (rule 7). |
| 12-15 14:13 | Fallback cleanup: the sampler removes the prep-q scrontab block itself after 13:15 UTC on 12-16. | Rule 7 holds even if this session stops before the end. |
| 12-15 14:14 | 3N file ready at start (exact size 51,715,949,000, unchanged since 2024). 2-body file missing at start; watched every 10 min (`tools/queue/me_watch.sh`). | Prompt: do not read partial files. |
