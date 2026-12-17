# Result D2-4-S

Job 63382171 (nat-D2-unit-ketscan, shared, 8 cpus, 00:30:00) was submitted and is PENDING, with seven kept-list runs and the list files written (measured: nat.py jobs output).

## Numbers
Triple counts per kept file (measured, `wc -l` in /pscratch/sd/h/heinzm/nat-study/runs/D2/unit-ketscan):
- e1E3 (emax=1, e3max=3): norep 20, rep 36, no3 50.
- e2E4 (emax=2, e3max=4): norep 140, rep 84, no3 218, all 224.

Runs in run_unit.sh: ms_e1E3_{norep,rep,no3} and ms_e2E4_{norep,rep,no3,all}, all with reference=He4 mode=mscheme, build 628d4c0. Logs and rc will appear in the same directory when the job runs.

## Notes
- Orbit order is ASSUMED, not confirmed from the code. ModelSpace.cc:262-280 loops N, l, j2, tz, which gives 0-1 -> e=0, 2-5 -> e=1, 6-11 -> e=2 (p/n pairs). Only the shell energy per index and index equality enter the lists, so a different order within a shell would not change the repeated-orbit classification. I did not check how indices are assigned from the valence_list set.
- Counts check: 56 = 20+36 at e1E3, 224 = 140+84 at e2E4.
