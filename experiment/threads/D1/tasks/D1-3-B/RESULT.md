Partly done: the table of all 30 runs is written, but the smallest crash/no-crash difference is a change of input, not a single variable, and the crash site is not located; the source has no obvious fixed-size stack array in the flow path.

Task D1-3-B. Done check: pass (crash_runs.csv has 30 rows = 8 crash10 + 8 crash11 + 4 h1e12 + 2 ref14ca + 7 ref12 + 1 ref14; RESULT names the difference and 3 proposed runs).

| What | Value | Kind | Source file |
|---|---|---|---|
| Crashing runs / working runs among the 30 | 22 crash (rc 139 x21, rc 134 x1: ca40 e14) / 8 ok | measured | crash_runs.csv (rc files) |
| Only run with "stack smashing detected" text | R/ref14ca/em1820_ca40_B0_e14/out.txt line 305 (rc 134); the other 21 show only SIGSEGV (time.txt "signal 11") with no message | measured | out.txt, time.txt |
| All 22 crashers: step-0 line is the last one printed, and it is cut mid-line ("Wallt 32."); out.txt is block-buffered, so "crash right after step 0" is only known from timing: crash 3 to 15 s after the step-0 Wallt (nnonly e10: step-0 Wallt 32 s, total 35.8 s; ca40 e14: 1238 s vs 1253 s; dn2lo ds025: 542 vs 545 s) | | measured | out.txt, time.txt |
| Flow file of crashers has the step-0 line only (1 line); working ref12 o16 e10 has 104 | | measured | `*.flow_Rank0` |
| method=flow (not magnus) also crashes, even before the step-0 line is printed (stops after "done writing header and status") | rc 139 | measured | R/crash11/*_nn_flow/out.txt |
| Same crash with core_generator atan, imaginary-time, no Operators, NSmagnus, dsmax 0.25, ds_0 0.01 | rc 139 | measured | R/crash11/*nn_atan, nn_imtime, nn_noops; R/crash10/*nsmag, *ds025* |
| Threads / launcher: all runs OMP_NUM_THREADS = threads of layout (16, 32, 128), OPENBLAS_NUM_THREADS=1, taskset, no ulimit, no OMP_STACKSIZE in any of the 6 job scripts; same binary /pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++ for all 30 | | measured | R/<set>/job_*.sh |
| Smaller emax with 8 threads works (EM1820 B0 e6, e8 on cpu-16x8) | rc 0 | measured | R/b0small (via nat.py runs) |

Smallest differences (everything else equal, same layout, binary, hw16, e3max 24, Operators, method magnus):
1. O16, EM1820, B0, emax 10, cpu-8x16: with 3N file (R/ref12/em1820_o16_B0_e10) rc 0 versus 3bme=none (R/crash11/em1820_o16_B0_e10_nnonly) rc 139. Only the 3N input differs (HF: EHF -90.31 vs -151.49; |H|0 16712 vs 16804).
2. O16, emax 10, 3N included, cpu-8x16: EM1820 (ref12) rc 0 versus DN2LO394 or NNLOsat (R/crash10 *_ds025, *_nsmag) rc 139. Only the interaction differs.
3. emax 14, cpu-1x128 128 threads: O16 (R/ref14) rc 0 versus Ca40 and Ca48 (R/ref14ca) rc 134/139. Only the nucleus differs (|H|0 59422 for O16, 28891 and 25955 for Ca; EHF -90.3, -247.2, -303.6).
4. Natural-orbital runs on cpu-4x32, eb14, same nucleus and 3N: es10 and below rc 0 (R/h1nat, listed by nat.py runs), es12 rc 139 (R/h1e12, all four: o16/ca40 x B1/B2). Only emax_imsrg-es (es 12 versus 10) differs. Counter-case: R/ref12/em1820_ca48_B2_eb12_es12 (eb12, es12) rc 0.
No single variable separates the sets: not threads (16, 32, 128 appear on both sides), not memory (a crasher uses 5.7 GB, a working run 126 GB), not method (magnus, NSmagnus, flow all crash), not interaction alone (EM1820 NN-only crashes), not nucleus alone, not emax alone (e9 to e14 crash; e6 to e14 work). Working runs exist only for EM1820 with 3N and (O16 at any emax up to 14; Ca at e10/e12 only; es up to 10). That is a value-dependent failure, consistent with an out-of-bounds write or a threading/BLAS problem that depends on the data, not with a fixed capacity.

Candidate lines (baseline source /pscratch/sd/h/heinzm/nat-study/main/src, HEAD 9ab3ee49 on nat-experiment/main; the binary was built from commit f16af77 of nat-experiment/prep-cpu per BUILDINFO, so these line numbers are from main, not verified identical to the build). Not verified by running anything. Ranked:
1. IMSRGSolver.cc:277-283 -> Commutator::BCH_Product / BCH_Transform (the first operation after the step-0 line; the 3.5 to 15 s timing says the crash is here, in the first commutator calls, Ncomm 4 in working runs). The 2-body commutators in Commutator.cc run in OpenMP regions; candidate failure is a thread-private or stack-allocated object in those regions. I found no `char buf[]`, VLA, alloca or large local C array in Commutator*.cc/Operator.cc/IMSRGSolver.cc/Generator.cc (grep), so this ranking is by position in the flow, not by a visible bad line.
2. BLAS: libsci_gnu_mpi_mp (threaded Cray libsci) is linked (BUILDINFO ldd) and is called inside OpenMP code; OPENBLAS_NUM_THREADS=1 does not limit libsci. A libsci-internal stack problem (threads of the library using the OpenMP stack size) would give SIGSEGV and "stack smashing" depending on matrix shapes, which would explain the data dependence. Two other builds exist: /pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci and .../openblas-zen3.
3. Commutator.cc:3107-3109 and 3575-3584 (Hash_comm232_key, Hash_comm232_key2/Unhash): key fields packed in 8 bits each; an index or J above 255 collides. Orbit count at emax 14 is 240, so no overflow by counting; and it is only the 3N path, but NN-only runs crash too, so this is unlikely to be the main cause. Listed only because it is the one fixed-width packing found.
4. Generator.cc / imaginary-time and atan generators: excluded by data (crash with atan, imaginary-time, flow).
5. ReadWrite.cc:929/1123/1317 `char header[...]` and `char line[LINESIZE]`: read paths, already finished before step 0; excluded by timing.

Proposed runs (not submitted; all use EM1820 O16 NN-only e10, i.e. R/crash11/em1820_o16_B0_e10_nnonly input, `3bme=none method=magnus basis=HF emax=10`, 36 s and 5.7 GB each; fill the bundle with the others to avoid a wasted node):
A. Same input, build openblas-zen3 (`--build /pscratch/sd/h/heinzm/nat-prep/cpu/builds/openblas-zen3`), layout cpu-8x16. No crash -> libsci is the cause; crash -> not BLAS.
B. Same input, baseline build, layout cpu-32x4 (4 threads) and, as a second slot, cpu-16x8 (8 threads, as in b0small). No crash at 4 -> thread-count dependent (race or thread stack); crash at 4 -> deterministic bug independent of threads.
C. Same as the dn2lo394 NN-only input (R/crash10/dn2lo394_o16_B0_e10_nnonly) with emax=6 and emax=8, baseline build, cpu-16x8 (about 1 min and 5 min). No crash -> the failure needs size/emax (supports a capacity or stack-size effect); crash -> the failure is tied to the interaction/HF state, not size.
Expected under hypotheses: libsci -> A passes, B and C unchanged; threading -> B(4) passes; data/OOB bug -> A, B all crash, C decides size dependence.

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/data/crash_runs.csv; this file.

Not done or not verified: no backtrace exists anywhere (no core, no stderr beyond the single "stack smashing" line); the crash site is inferred only from timing. The build commit f16af77 source was not diffed against main/src. The slurm-*.out files contain only the /usr/bin/time and memory summary, no crash text, so slurm_tail3 in the CSV is that summary. The CSV has no per-run "ulimit"/OMP_STACKSIZE value because none is set in any job script; the cell holds that statement. h1nat es10 etc. were cited from `nat.py runs --thread Q4`, not added as CSV rows (outside the six sets).

Notes: (1) out.txt is block-buffered, so its last printed line is not the crash point. (2) intref14 (dn2lo394 and nnlosat B0 e14, rc 139) is a further crash set outside the six; not read.

Next: submit A, B, C as one filled cpu-16x8 bundle (A and C need 8 slots, B needs a 4-thread layout of its own), then decide between a libsci workaround (openblas-zen3 build for all emax 14 / es12 runs) and a thread-count change.
