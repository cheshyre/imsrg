# Result Q3-1-C: collector script written; it reproduces the Part E EHF, Core Energy and step counts of the two HF IMSRG(3)-N7 runs.

Script: `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/collect.py` (Python 3.6, stdlib). Test output: `/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tasks/Q3-1-C/test_output.csv` (99 rows: 3 in `e`, 96 in `c2`).

## Numbers (measured, from test_output.csv, runs in /pscratch/sd/h/heinzm/nat-prep/e8/runs/e/)
| Run | EHF | E_final (Core Energy) | steps | s_final | s/step | rc |
|---|---|---|---|---|---|---|
| I3_HF4_e3b2_E36_T16 | -89.6051528 | -118.899391 | 111 | 53.51090 | 1.31 | 0 |
| I3_HF6_e3b4_E36_T48 | -90.0183214 | -124.752850 | 109 | 52.40543 | 12.52 | 0 |
| I3_NAT12-8_e3b4_E36_T64 (cut by time limit) | -90.3134971 | empty | 32 | 13.99437 | 28.24 | empty |

All match REPORT.md Part E (EHF, Core Energy, 111 and 109 steps; 1.31 and 12.5 s/step; NAT 32 steps, 28.2 s/step, setup 882 s). IMSRG(2) c2 runs also parse (e.g. HF8_16x8_r0: EHF -90.2587733, E_final -126.886466, 104 steps).

## Method
- Accepts both layouts: nat.py bundle (`args.txt`, `out.txt`, `time.txt`, `rc`) and prep (`meta.txt` with `args=`/`exit=`, `out.log`, `time.log`).
- Flow rows are read from stdout; s per flow step = (Walltime column last - first)/(rows - 1). Works for cut runs.
- Threads: from `OMP_NUM_THREADS` in the set's `job_*.sh`, else `meta.txt`.
- E_triples: from the line `Perturbative triples:  dE -> E` (src/imsrg++.cc line 1100, printed only for magnus with perturbative_triples=true); the column holds dE. Not tested on a real output (no prep run had it): not verified.

## Notes
- t_setup_s is filled only for timestamped (prep) outputs; bundle `out.txt` has no timestamps, so it stays empty there.
- For the cut NAT run rc is empty (no `exit=` in meta), E_final empty, as expected.
