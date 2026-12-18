# Task D1-8-A: Submit small `shared` copies of the pending test runs, each with a gate on its known answer

Do this now: open `tasks/D1-7-A/mset.sh`, `tasks/D1-6-A/xform3.sh`, and `tasks/D1-6-C/crashF.runs` (paths below are relative to `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1`).

Thread D1, cycle 8, task 1 of 1 in this cycle. Time: about 20 minutes of your work. Node-hours: about 2.6 (14 shared jobs).

Why: the originals (xform3 63406309, mset 63410817, crashF 63406398) wait in the regular queue. Small, short jobs can fill gaps. Do NOT cancel the originals.

## Steps

1. Write a generator `tasks/D1-8-A/make.py` that takes the imsrg++ arguments of each run from the three files above and writes one job script per run to `tasks/D1-8-A/<set>_<run>.sh`. Change only three things in the arguments: every path that points into the old run directory (including `scratch=`), and `intfile=`, `flowfile=` to the run name. New run directories: `/pscratch/sd/h/heinzm/nat-study/runs/D1/<set>/<run>/`, with `args.txt` in each.
2. Each script does this: create the run directory (and its `scr` directory if `scratch=` is used), change into it, write `run.info` with start time, host, job id, `ulimit-s $(ulimit -s)`, and `OMP_STACKSIZE ${OMP_STACKSIZE:-unset}`; run `OMP_NUM_THREADS=<threads> OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false timeout <limit minus 120 s> /usr/bin/time -v -o time.txt <binary> <arguments> > out.txt 2>&1`, write `rc`, append the end time to `run.info`. No taskset, no srun. The last line is `python3 /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tools/gate.py <run dir> [E0] | tee gate.txt; exit ${PIPESTATUS[0]}`, so that the job fails if the answer is wrong.
   - Sets `xform3s` and `msets`: the script contains `export OMP_STACKSIZE=1G`.
   - Set `crashFs`: the script must NOT contain an export of OMP_STACKSIZE; a comment says that it comes from the submitting shell. This route is under test.

   | Set | Run | Binary | --cpus | threads | --mem | --time | E0 for the gate |
   |---|---|---|---|---|---|---|---|
   | xform3s | X_B1_e10_s6, Y_B1_e10_s6 | builds/916139d | 32 | 16 | 45G | 00:30:00 | X -126.392345185, Y -126.417390051 |
   | msets | H_B1_e8_s6, D1_e8_s4, D1r_e8_s4, D1hr_e8_s4, S_nnlosat_B1_e8_s4 | builds/43f9269 | 32 | 16 | 25G | 00:30:00 | H -126.392345185, D1 -121.742968581, others none |
   | msets | Y_B1_e10_s6, P_B1_e10_s6, T_B1_e10_s6 | builds/43f9269 | 32 | 16 | 45G | 00:30:00 | Y -126.417390051, others none |
   | msets | X_B1_e14_s6 (arguments from xform3.sh) | builds/43f9269 | 64 | 32 | 95G | 01:30:00 | -126.392345185 |
   | crashFs | F_em1820_o16_B0_e10 | baseline binary | 32 | 16 | 45G | 01:15:00 | none |
   | crashFs | F_em1820_o16_B0_e12 | baseline binary | 64 | 32 | 80G | 02:00:00 | none |
   | crashFs | F_em1820_o16_B2_eb14_es12 | baseline binary | 64 | 32 | 100G | 02:30:00 | none |

   Binaries: `/pscratch/sd/h/heinzm/nat-study/<builds/...>/libsci-zen3/imsrg++`; baseline: `/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++`. The run F_dn2lo394_o16_B0_e10_ds025 is left out.
3. Check every script with `bash -n`, and check that every input file named in the arguments exists. The 43f9269 binary does not exist yet; that is expected.
4. Submit each script from a shell with `export OMP_STACKSIZE=1G`: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread D1 --name <set>-<run> --qos shared --cpus <n> --mem <m> --time <t> --run-dir /pscratch/sd/h/heinzm/nat-study/runs/D1/<set> <script>`. Create the set directories first. Add `--after 63410782` (the build job) for set `msets` only.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread D1` lists 14 new jobs (2 xform3s, 9 msets, 3 crashFs), and RESULT.md has a table run -> job id.

## Write

`tasks/D1-8-A/RESULT.md`, in the form of `experiment/framework/templates/RESULT.md`; the generator and the scripts in `tasks/D1-8-A/`; the run directories. Nothing else. Do not commit; the lead commits.

## If something is off

- `REFUSED`: write the full message into RESULT.md, go on with the other runs.
- A job starts while you work: do not read its result.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
