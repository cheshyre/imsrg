# CPU performance of imsrg++ on Perlmutter — prep session 1

Final, 2026-12-15 23:25 UTC. All numbers are **measured** unless labeled *estimate* or *derived*. Machine: Perlmutter CPU node, 2x AMD EPYC 7763 (2 sockets x 64 cores, SMT2), 8 NUMA domains of 16 cores (NPS4: domain d = cores 16d..16d+15 plus their SMT siblings 128+16d..), 503 GB available. Interaction: EM 1.8/2.0, NN me2j (emax16, e2max32) + 3N NO2B (e3max=24, single precision), hw=16 — every run except the build check used NN+3N; no run was NN-only, and Minnesota was used only for the build check.

## Recommended build

`libsci-zen3`: PrgEnv-gnu 8.7.0 (g++ 14.3), cray-libsci 26.03.0 (OpenMP variant, implicit via CC), `-O3 -DNDEBUG -march=znver3`, cmake/3.30.2, commit f16af77b. Recipe: `tools/build-perlmutter.sh libsci-zen3` (needs the header-only Boost shim in `tools/cmake/boost-shim`, because system Boost 1.66 has no CMake config). Binary: `/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++` with `BUILDINFO`. Passes the build check (EHF -104.7160805, core -142.649636, OBDM traces 7.9999999998, R2_p1 53.786476645, OBDM difference 7.0e-9) on login and compute nodes.
The BLAS library hardly matters: 16O emax=10 on 128 threads ran in 1114.4 s (libsci-zen3), 1114.8 s (libsci, no arch flag) and 1130.1 s (system OpenBLAS 0.3, +1.4%), with identical energies. AOCL is not installed on Perlmutter.

## Main finding: pack narrow runs, do not use 128 threads per run

IMSRG(2) hardly speeds up beyond 16-32 threads (16O emax=10: 8 threads 1966 s, 16 1503 s, 32 1177 s, 64 1052 s, 128 1106 s). Memory per run does not depend on the thread count. Several runs per node therefore multiply throughput: 16O emax=8, 16x8 threads gives 129 runs/node-hour vs 12.8 for 1x128 (10x); emax=10 16x8: 22.6 vs 3.3 (6.9x); emax=12 8x16: 5.1 vs 0.95 (5.3x). Peak memory is reproducible within 0.3% across 30+ identical packed runs, so packing up to ~90% of the 503 GB is safe (measured: 16x27.9 GB = 446 GB, 8x57.2 GB = 458 GB). The `shared` QOS with 8 cores (`-c 16`) gives the same per-run speed as packing (emax=8 415 s, emax=10 2355 s), so narrow runs can also be submitted individually.

## Recommended job shapes (wall = measured x 1.5, rounded up)

Pack k runs per exclusive node (`-C cpu -q regular -N 1 --exclusive`), run i bound with `OMP_PROC_BIND=close OMP_PLACES={i*T}:T` (see `tools/run1.sh`), or submit each run to `-q shared -c 2T --mem=M`. Memory M is the measured peak + 10% (deterministic); wall has a 1.5x margin.

| workload | emax | layout per node | threads/run | mem/run | measured wall/run | wall limit (1.5x) | runs per node-hour |
|---|---|---|---|---|---|---|---|
| IMSRG(2) gs | 6 | 16x8 | 8 | 2 GB | not measured packed (61-66 s at 128 thr) | 10 min (*estimate*) | — |
| IMSRG(2) gs | 8 | 16x8 | 8 | 10 GB | 448 s (16O) | 12 min (16O), 13 min (48Ca, *estimate* x1.09) | 129 |
| IMSRG(2) gs | 10 | 16x8 | 8 | 30 GB | 2554 s (16O) | 64 min (16O), 74 min (48Ca: 2948 s measured) | 22.6 (16O), 19.5 (48Ca) |
| IMSRG(2) gs | 12 | 8x16 | 16 | 63 GB | 5676 s (16O), 6145 s (48Ca) | 2.4 h (16O), 2.6 h (48Ca) | 5.1 (16O), 4.7 (48Ca) |
| IMSRG(2) gs | 14 | 1x128 (3x32 *estimate*) | 128 | 131 GB (16O), 158 GB (48Ca) | 15604 s (16O), 17125 s (48Ca), 128 thr | 6.5 h (16O), 7.2 h (48Ca) | 0.23 / 0.21 (1x128) |
| OBDM (full density) | 8 | 8x16 | 16 | 10 GB | 1700 s (16O, 190 transf.) | 43 min | 16.9 |
| OBDM (full density) | 10 | 8x16 | 16 | 31 GB | 16842 s (16O, 322 transf.; 4x32: 14338 s, 1.0 per node-h) | 7.1 h | 1.71 |
| OBDM (full density) | 12 | 4x32 *estimate* | 32 | 63 GB | *derived* ~22 h at 128 thr (504 x 156 s) | 33 h (*derived*) | — |
| NAT basis + IMSRG(2) | 12->8 / 12->10 | 4x32 *estimate* | 32 | 63 GB | 841 s / 1469 s (1x128) | 21 / 37 min (1x128) | — |
| NAT basis + IMSRG(2) | 14->10 | 4x32 | 32 | 85 GB | 3211 s | 81 min | 4.5 |
| NAT basis + IMSRG(2) | 16->10 | 4x32 | 32 | 105 GB | 4992 s | 2.1 h | 2.9 |
| IMSRG(2) + pert. triples | 6-10 | as IMSRG(2) | | as IMSRG(2) | triples add 2.6 s / 21.5 s / 144 s at emax 6/8/10 (128 thr) | as IMSRG(2) + 15% | |
| IMSRG(3) | — | **not usable** (see below) | | | | | |

Notes:
- 48Ca costs 1.0-1.1x 16O for the same emax in IMSRG(2) (128 thr: e10 1193 vs 1105 s, e12 3895 vs 3795 s) and the same memory, but ~2x per density transformation (e8: 17.4 vs 8.2 s; e12 R2 transform 322 vs 156 s), so the density of 48Ca costs ~2x (measured full density at emax=10 on 128 threads: 48Ca 27737 s for 322 transformations = 86.1 s each, wall 28926 s, vs 16O 13930 s = 43.3 s each). For 48Ca at emax=10 use 8x16 with a 14 h limit (*estimate*: 2 x the 16O 8x16 measurement x 1.5).
- The density is one Magnus transformation per element; its cost per transformation equals that of transforming one scalar operator (R2_p1), which every run measured: 2.3, 8.2-11.0, 43, 156, 778 s at emax 6, 8, 10, 12, 14 (16O, 128 thr). A full density at emax=12 (504 transformations) is ~22 h single (*derived*); emax=14 is out of reach.
- Basis construction time (read + HF + MP2 density + NAT + truncation) is 650 s (e12), 1190 s (e14), 2250 s (e16) for 16O on 128 threads; the 3N read is 205, 355, 585 s of that.
- The 3N NO2B file read (51.7 GB, e3max=24) costs 7-585 s per run depending on emax and is done independently by every run; at emax=10 it took 95 s for one reader (128 threads), ~130 s each with 8 simultaneous readers (8x16) and 167-176 s each with 16 (16x8); part of that is the lower thread count per run.
- Binding: differences are below 10%. For 16-64 threads close (consecutive cores, NUMA-local) is as good or better than spread; at 128 threads unbound was fastest (1042 s vs 1106 s close, 1118 s spread).

# Measurements

All numbers below are measurements on Perlmutter CPU nodes (2x AMD EPYC 7763, 128 cores, 503 GB available), build libsci-zen3, interaction EM 1.8/2.0 NN (me2j, emax16 e2max32) + 3N NO2B (e3max=24, single precision), hw=16, unless stated. Wall time and peak RSS from /usr/bin/time -v per run; phase times from timestamped output lines. Per-run CSVs: data/*.csv; profiler tables: data/profiles/.

## IMSRG(2) against emax (NN+3N, 128 threads, close binding, libsci-zen3)

| nucleus | emax | wall s | wall min | peak RSS GB | read s | HF+MBPT s | flow s | flow steps (so far) | N_Omega | s per op transform | job | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ca48 | 6 | 66 | 1.1 | 1.7 | 8 | 9 | 40 | 91 | 16 | 4.5 | 63251424 | ok |
| Ca48 | 8 | 305 | 5.1 | 8.3 | 32 | 45 | 181 | 98 | 17 | 22.9 | 63251424 | ok |
| Ca48 | 10 | 1193 | 19.9 | 28.0 | 95 | 196 | 713 | 97 | 17 | 92.2 | 63251426 | ok |
| Ca48 | 12 | 3895 | 64.9 | 57.4 | 211 | 470 | 2560 | 97 | 17 | 321.8 | 63251428 | ok |
| Ca48 | 14 | 17125 | 285.4 | 143.5 | 364 | 900 | 12935 | 97 | 17 | 1450.1 | 63251430 | ok |
| O16 | 6 | 61 | 1.0 | 1.7 | 7 | 7 | 41 | 109 | 11 | 2.3 | 63251423 | ok |
| O16 | 8 | 280 | 4.7 | 8.3 | 31 | 33 | 192 | 104 | 11 | 11.0 | 63251423 | ok |
| O16 | 10 | 1105 | 18.4 | 27.9 | 95 | 132 | 787 | 103 | 11 | 43.1 | 63251425 | ok |
| O16 | 12 | 3795 | 63.2 | 57.3 | 220 | 338 | 2917 | 103 | 11 | 155.6 | 63251427 | ok |
| O16 | 14 | 15604 | 260.1 | 119.0 | 362 | 698 | 12966 | 103 | 11 | 777.5 | 63251429 | ok |

Fitted power laws t = c * emax^p (log-log least squares; only completed runs):

| nucleus | emax range | points | p (wall) | p (flow) | p (peak RSS) |
|---|---|---|---|---|---|
| Ca48 | 6-14 | 5 | 6.42 | 6.66 | 5.18 |
| Ca48 | 8-14 | 4 | 7.07 | 7.50 | 4.98 |
| O16 | 6-14 | 5 | 6.44 | 6.68 | 4.99 |
| O16 | 8-14 | 4 | 7.09 | 7.44 | 4.70 |

## One-body density matrix (compute_obdm=true)

| run | emax | threads | runs/node | wall s | peak RSS GB | flow s | n transforms | density s | s per transform | job | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ca48_e8_obdm | 8 | 128 | 1 | 3596 | 8.3 | 180 | 190 | 3299 | 17.36 | 63251433 | ok |
| Ca48_e10_obdm | 10 | 128 | 1 | 28926 | 27.9 | 712 | 322 | 27737 | 86.14 | 63251435 | ok |
| O16_e8_obdm_8x16_r0 | 8 | 16 | 8 | 1676 | 8.2 | 171 | 190 | 1372 | 7.22 | 63253433 | ok |
| O16_e8_obdm_8x16_r1 | 8 | 16 | 8 | 1699 | 8.2 | 171 | 190 | 1396 | 7.35 | 63253433 | ok |
| O16_e8_obdm_8x16_r2 | 8 | 16 | 8 | 1688 | 8.2 | 168 | 190 | 1389 | 7.31 | 63253433 | ok |
| O16_e8_obdm_8x16_r3 | 8 | 16 | 8 | 1692 | 8.2 | 169 | 190 | 1392 | 7.33 | 63253433 | ok |
| O16_e8_obdm_8x16_r4 | 8 | 16 | 8 | 1677 | 8.2 | 171 | 190 | 1376 | 7.24 | 63253433 | ok |
| O16_e8_obdm_8x16_r5 | 8 | 16 | 8 | 1701 | 8.2 | 171 | 190 | 1399 | 7.36 | 63253433 | ok |
| O16_e8_obdm_8x16_r6 | 8 | 16 | 8 | 1698 | 8.3 | 168 | 190 | 1399 | 7.36 | 63253433 | ok |
| O16_e8_obdm_8x16_r7 | 8 | 16 | 8 | 1678 | 8.2 | 170 | 190 | 1377 | 7.25 | 63253433 | ok |
| O16_e8_obdm | 8 | 128 | 1 | 1827 | 8.3 | 193 | 190 | 1551 | 8.16 | 63251431 | ok |
| O16_e10_obdm_8x16_r0 | 10 | 16 | 8 | 16807 | 27.9 | 875 | 322 | 15276 | 47.44 | 63253435 | ok |
| O16_e10_obdm_8x16_r1 | 10 | 16 | 8 | 16800 | 27.9 | 872 | 322 | 15268 | 47.42 | 63253435 | ok |
| O16_e10_obdm_8x16_r2 | 10 | 16 | 8 | 16811 | 27.8 | 880 | 322 | 15274 | 47.43 | 63253435 | ok |
| O16_e10_obdm_8x16_r3 | 10 | 16 | 8 | 16842 | 27.9 | 879 | 322 | 15305 | 47.53 | 63253435 | ok |
| O16_e10_obdm_8x16_r4 | 10 | 16 | 8 | 16702 | 27.9 | 876 | 322 | 15174 | 47.13 | 63253435 | ok |
| O16_e10_obdm_8x16_r5 | 10 | 16 | 8 | 16816 | 27.9 | 880 | 322 | 15286 | 47.47 | 63253435 | ok |
| O16_e10_obdm_8x16_r6 | 10 | 16 | 8 | 16758 | 27.9 | 878 | 322 | 15228 | 47.29 | 63253435 | ok |
| O16_e10_obdm_8x16_r7 | 10 | 16 | 8 | 16768 | 27.8 | 878 | 322 | 15239 | 47.33 | 63253435 | ok |
| O16_e10_obdm_4x32_r0 | 10 | 32 | 4 | 14226 | 27.9 | 761 | 322 | 13018 | 40.43 | 63253434 | ok |
| O16_e10_obdm_4x32_r1 | 10 | 32 | 4 | 14186 | 27.9 | 756 | 322 | 12981 | 40.31 | 63253434 | ok |
| O16_e10_obdm_4x32_r2 | 10 | 32 | 4 | 14338 | 27.9 | 762 | 322 | 13130 | 40.78 | 63253434 | ok |
| O16_e10_obdm_4x32_r3 | 10 | 32 | 4 | 14226 | 27.9 | 748 | 322 | 13032 | 40.47 | 63253434 | ok |
| O16_e10_obdm | 10 | 128 | 1 | 15045 | 27.9 | 792 | 322 | 13930 | 43.26 | 63251432 | ok |

## Thread scaling, 16O emax=10

| threads | binding | wall s | read s | HF+MBPT s | flow s | s per op transform | peak RSS GB | job | status |
|---|---|---|---|---|---|---|---|---|---|
| 8 | close | 1966 | 156 | 672 | 1022 | 56.1 | 27.8 | 63251934 | ok |
| 8 | spread | 2129 | 172 | 684 | 1144 | 62.4 | 27.9 | 63251935 | ok |
| 16 | close | 1503 | 125 | 409 | 871 | 47.0 | 27.8 | 63251936 | ok |
| 16 | spread | 1465 | 130 | 410 | 830 | 45.3 | 27.8 | 63251938 | ok |
| 32 | close | 1177 | 107 | 244 | 741 | 40.1 | 27.9 | 63251939 | ok |
| 32 | spread | 1269 | 112 | 302 | 768 | 41.7 | 27.9 | 63251940 | ok |
| 64 | close | 1052 | 100 | 168 | 704 | 37.6 | 27.9 | 63251941 | ok |
| 64 | spread | 1157 | 101 | 201 | 766 | 42.2 | 27.9 | 63251942 | ok |
| 128 | close | 1106 | 95 | 135 | 786 | 42.7 | 27.9 | 63251949 | ok |
| 128 | close | 1114 | 96 | 134 | 793 | 43.1 | 27.9 | 63249718 | ok |
| 128 | none | 1042 | 87 | 150 | 717 | 42.2 | 28.0 | 63251943 | ok |
| 128 | spread | 1118 | 96 | 136 | 794 | 43.4 | 28.0 | 63251943 | ok |

## Packing (16O, close binding to consecutive core blocks)

| emax | layout | runs | mean wall s | max wall s | runs per node-hour | sum peak RSS GB | job | status |
|---|---|---|---|---|---|---|---|---|
| 8 | 1x128 | 1 | 280 | 280 | 12.8 | 8.3 | 63251944 | ok |
| 8 | 2x64 | 2 | 240 | 242 | 29.7 | 16.5 | 63251946 | ok |
| 8 | 4x32 | 4 | 251 | 254 | 56.8 | 33.0 | 63251947 | ok |
| 8 | 8x16 | 8 | 306 | 308 | 93.7 | 65.8 | 63251948 | ok |
| 8 | 16x8 | 16 | 444 | 448 | 128.7 | 131.7 | 63254507 | ok |
| 10 | 1x128 | 1 | 1106 | 1106 | 3.3 | 27.9 | 63251949 | ok |
| 10 | 2x64 | 2 | 1040 | 1044 | 6.9 | 55.7 | 63251950 | ok |
| 10 | 4x32 | 4 | 1205 | 1219 | 11.8 | 111.4 | 63251952 | ok |
| 10 | 8x16 | 8 | 1533 | 1540 | 18.7 | 222.8 | 63251953 | ok |
| 10 | 16x8 | 16 | - | - | - | - | 63271463 |  |
| 12 | 2x64 | 2 | 3781 | 3784 | 1.9 | 114.4 | 63254075 | ok |
| 12 | 4x32 | 4 | 4288 | 4311 | 3.3 | 228.8 | 63254076 | ok |
| 12 | 8x16 | 8 | - | - | - | - | 63271464 |  |

## Basis construction (HF + MP2 natural orbitals, then IMSRG(2) in the truncated space)

| nucleus | basis | emax (basis) | emax_imsrg | wall s | peak RSS GB | read s | HF+MBPT+NAT+trunc s | flow s | E (MeV) | job | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ca48 | NAT | 14 | 10 | 2557 | 76.9 | 356 | 1104 | 908 | -415.707 | 63251961 | ok |
| O16 | HF | 14 | 10 | 1836 | 76.9 | 366 | 630 | 739 | -124.348 | 63251962 | ok |
| O16 | NAT | 12 | 8 | 841 | 57.2 | 205 | 443 | 164 | -126.984 | 63251954 | ok |
| O16 | NAT | 12 | 10 | 1469 | 57.3 | 210 | 446 | 715 | -127.029 | 63251955 | ok |
| O16 | NAT | 14 | 8 | 1385 | 76.9 | 353 | 825 | 162 | -126.988 | 63251956 | ok |
| O16 | NAT | 14 | 10 | 2021 | 76.9 | 356 | 835 | 725 | -127.034 | 63251958 | ok |
| O16 | NAT | 14 | 10 | 3211 | 76.8 | 411 | 1962 | 727 | -127.034 | 63258619 | ok |
| O16 | NAT | 14 | 10 | 3203 | 76.8 | 410 | 1964 | 721 | -127.034 | 63258619 | ok |
| O16 | NAT | 14 | 10 | 3203 | 76.9 | 410 | 1940 | 739 | -127.034 | 63258619 | ok |
| O16 | NAT | 14 | 10 | 3193 | 76.8 | 411 | 1946 | 725 | -127.034 | 63258619 | ok |
| O16 | NAT | 16 | 8 | 2531 | 96.7 | 585 | 1666 | 166 | -126.975 | 63251959 | ok |
| O16 | NAT | 16 | 10 | 3247 | 96.7 | 581 | 1717 | 770 | -127.035 | 63251960 | ok |
| O16 | NAT | 16 | 10 | 4903 | 94.9 | 651 | 3305 | 748 | -127.035 | 63258622 | ok |
| O16 | NAT | 16 | 10 | 4921 | 94.9 | 649 | 3330 | 746 | -127.035 | 63258622 | ok |
| O16 | NAT | 16 | 10 | 4975 | 94.9 | 651 | 3386 | 741 | -127.035 | 63258622 | ok |
| O16 | NAT | 16 | 10 | 4992 | 94.9 | 651 | 3392 | 753 | -127.035 | 63258622 | ok |

## IMSRG(3) and perturbative triples (16O)

| run | emax | threads | mode | wall s | peak RSS GB | flow s | dE triples MeV | triples s (profiler) | job | status |
|---|---|---|---|---|---|---|---|---|---|---|
| O16_e10_pert_triples | 10 | 128 | pert_triples | 1182 | 28.0 | 944 | -0.05322421 | - | 63251964 | ok |
| O16_e4_IMSRG3_e3b2_E36 | 4 | 128 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=2 | 13 | 9.7 | - | - | - | 63251933 | segfault |
| O16_e4_b2E36_T16 | 4 | 16 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=2 | 8 | 9.4 | - | - | - | 63253041 | segfault |
| O16_e4_b2E36_T2 | 4 | 2 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=2 | 23 | 9.0 | - | - | - | 63253029 | segfault |
| O16_e4_b2E36_T4 | 4 | 4 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=2 | 14 | 9.1 | - | - | - | 63253033 | segfault |
| O16_e4_b2E36_T8 | 4 | 8 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=2 | 10 | 9.2 | - | - | - | 63253037 | segfault |
| O16_e4_v1-none | 4 | 128 | IMSRG3 e3max_imsrg=-1 emax_3body_imsrg=-1 | 103 | 13.9 | - | - | - | 63252660 | segfault |
| O16_e4_v2-E3i6 | 4 | 128 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=-1 | 15 | 9.9 | - | - | - | 63252662 | segfault |
| O16_e4_v3-b2 | 4 | 128 | IMSRG3 e3max_imsrg=-1 emax_3body_imsrg=2 | 13 | 9.7 | - | - | - | 63252663 | segfault |
| O16_e4_v4-emaximsrg4 | 4 | 128 | IMSRG3 e3max_imsrg=-1 emax_3body_imsrg=-1 | 104 | 13.9 | - | - | - | 63252664 | segfault |
| O16_e4_v5-b2E36-T1 | 4 | 1 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=2 | - | - | - | - | - | 63252665 | running/cancelled |
| O16_e4_v6-e3max12 | 4 | 128 | IMSRG3 e3max_imsrg=-1 emax_3body_imsrg=-1 | 105 | 13.9 | - | - | - | 63252666 | segfault |
| O16_e6_IMSRG3_e3b2_E36 | 6 | 128 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=2 | 222 | 475.5 | - | - | - | 63251493 | killed (OOM) |
| O16_e6_IMSRG3_e3b2_E36_T32 | 6 | 32 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=2 | 217 | 475.4 | - | - | - | 63251931 | killed (OOM) |
| O16_e6_IMSRG3_e3b2_E36_T8 | 6 | 8 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=2 | 892 | 475.4 | - | - | - | 63251930 | killed (OOM) |
| O16_e6_IMSRG3_e3b2_E36_dE3max4 | 6 | 128 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=2 | 36 | 47.2 | - | - | - | 63251932 | segfault |
| O16_e6_IMSRG3_e3b4_E310 | 6 | 128 | IMSRG3 e3max_imsrg=10 emax_3body_imsrg=4 | 260 | 475.5 | - | - | - | 63251497 | killed (OOM) |
| O16_e6_IMSRG3_e3b4_E36 | 6 | 128 | IMSRG3 e3max_imsrg=6 emax_3body_imsrg=4 | 221 | 475.4 | - | - | - | 63251494 | killed (OOM) |
| O16_e6_IMSRG3_e3b4_E38 | 6 | 128 | IMSRG3 e3max_imsrg=8 emax_3body_imsrg=4 | 234 | 475.5 | - | - | - | 63251495 | killed (OOM) |
| O16_e6_IMSRG3_e3b6_E310 | 6 | 128 | IMSRG3 e3max_imsrg=10 emax_3body_imsrg=6 | - | - | - | - | - | 63251498 | running/cancelled |
| O16_e6_IMSRG3_e3b6_E38 | 6 | 128 | IMSRG3 e3max_imsrg=8 emax_3body_imsrg=6 | 252 | 475.5 | - | - | - | 63251496 | killed (OOM) |
| O16_e6_pert_triples | 6 | 128 | pert_triples | 59 | 1.7 | 44 | -0.05190109 | - | 63251499 | ok |
| O16_e8_pert_triples | 8 | 128 | pert_triples | 281 | 8.3 | 213 | -0.05305381 | - | 63251963 | ok |


# IMSRG(3)

With this commit IMSRG(3) cannot be used at the planned scale:
- With 2 or more OpenMP threads every IMSRG(3) run segfaults (signal 11) in the first call of comm233_pp_hhss (16O emax=4 at 2, 4, 8, 16, 128 threads; truncations: none, e3max_imsrg=6, emax_3body_imsrg=2, emax_imsrg=4, global e3max=12, dE3max=4). With 1 thread the same run proceeds (first flow step after 258 s; the run did not finish within the 1 h limit).
- At 16O emax=6 the first comm233 call needs 434 GB with 8 threads and exceeds the node (OOM at 475-498 GB) with 32 and 128 threads, for all tested (emax_3body_imsrg, e3max_imsrg) = (2,6), (4,6), (4,8), (6,8), (4,10). The driver builds the three-body operator on the untruncated model space ("593090 out of 593090" 3-body states kept, default dE3max=99, OccNat3Cut=-1), so these truncations do not bound the memory.
- Perturbative triples (perturbative_triples=true) work and are cheap (see above).
This needs a code fix (thread safety of comm233_pp_hhss, and the IMSRG(3) truncation applied before the 3-body operator is allocated) before the study plans IMSRG(3) runs. Per the rules, the physics code was not changed.

# Not measured

- IMSRG(3) timings (above): no completed multithreaded IMSRG(3) run.
- Packing at emax=6 and emax=14; full density at emax=12 and 14 (only per-transformation cost, from the operator transformations); 48Ca packing only at e10 (16x8) and e12 (8x16); thread scaling at emax other than 10; SMT (256 threads); AOCL.
- 40Ca: not run (expected close to 48Ca at the same emax: same number of orbits, fewer particles; *estimate*).
- Runs with NN-only: none. All timings include the 3N NO2B read at e3max=24; a lower e3max would read faster.
- The time per run in the shared QOS depends on the neighbours on the node; measured once per emax.

# Budget

Ledger: data/ledger.csv (node-hours = nodes x elapsed; shared-QOS jobs counted as whole nodes). About 2 node-hours were lost to my mistake of writing time limits as HH:MM (Slurm read them as MM:SS); those jobs were resubmitted. Decisions and their reasons: DECISIONS.md.
