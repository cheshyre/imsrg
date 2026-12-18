# Task D1-6-B: Submit crashE, which finds the thread stack size that stops the crash after flow step 0

Do this now: `cat /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-4-B/crashD.sh`.

Thread D1, cycle 6, task 2 of 2 in this cycle. Time: about 15 minutes of your work. Node-hours: 0.25 (half a cpu node, shared QOS, 00:30:00).

L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`, C = `L/experiment/threads/D1/tasks/D1-6-B`, R = `/pscratch/sd/h/heinzm/nat-study/runs/D1`, N = `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py`, BIN = `/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++` (the binary of the crashes).
Background: in crashD, OMP_STACKSIZE=1G stopped the crash for two inputs. Open: how much is enough, whether a finite `ulimit -s` also helps, and whether 64M holds at emax 12.

## Steps

1. Write `C/crashE.sh`: 8 runs side by side, each in its own directory `R/crashE/<run>`, each with 8 threads. Per run: a subshell that sets `ulimit -s <value>`, then sets or unsets OMP_STACKSIZE, writes run.info with start time, host, `ulimit -s` and `${OMP_STACKSIZE:-unset}` (written after they are set), and runs `OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false timeout 1620 /usr/bin/time -v -o time.txt BIN <args> > out.txt 2>&1; echo $? > rc`. Final `wait`. No taskset (the job gets an arbitrary half of the node), no gdb.
   Args `DN9` = those of S_dn2lo394_e9_nn and `EM10` = those of S_em1820_e10_nnonly in crashD.sh, intfile/flowfile = run name; every other argument unchanged except emax where given.

   | Run | Args | ulimit -s | OMP_STACKSIZE |
   |---|---|---|---|
   | E0_dn9_unlim_unset | DN9 | unlimited | unset |
   | E1_dn9_8192_unset | DN9 | 8192 | unset |
   | E2_dn9_unlim_4M | DN9 | unlimited | 4M |
   | E3_dn9_unlim_8M | DN9 | unlimited | 8M |
   | E4_dn9_unlim_16M | DN9 | unlimited | 16M |
   | E5_dn9_unlim_64M | DN9 | unlimited | 64M |
   | E6_em12_unlim_8M | EM10 with emax=12 | unlimited | 8M |
   | E7_em12_unlim_64M | EM10 with emax=12 | unlimited | 64M |

2. `bash -n C/crashE.sh`, and check that the script has 8 run lines with the settings of the table.
3. `N submit --thread D1 --name crashE --qos shared --cpus 128 --time 00:30:00 --run-dir R/crashE C/crashE.sh` (mkdir R/crashE first).
4. `N jobs --thread D1`, note the job id.

A run that ends with rc 124 is expected (time limit); only passing flow step 1 matters.

## Done when

`N jobs --thread D1` lists nat-D1-crashE.

## Write

`C/crashE.sh` and `C/RESULT.md`, in the form of `L/experiment/framework/templates/RESULT.md`. Nothing else outside C and R/crashE. Do not commit; the lead does.

## If something is off

- `submit` refuses: quote the refusal in RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
