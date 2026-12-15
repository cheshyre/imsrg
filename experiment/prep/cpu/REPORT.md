# CPU performance of imsrg++ on Perlmutter — prep session 1 (DRAFT, updated 2026-12-15 17:05 UTC)

Draft: emax=14, full density at emax=10 and some packing runs are still running. Final version follows.

# Measurements

All numbers below are measurements on Perlmutter CPU nodes (2x AMD EPYC 7763, 128 cores, 503 GB available), build libsci-zen3, interaction EM 1.8/2.0 NN (me2j, emax16 e2max32) + 3N NO2B (e3max=24, single precision), hw=16, unless stated. Wall time and peak RSS from /usr/bin/time -v per run; phase times from timestamped output lines. Per-run CSVs: data/*.csv; profiler tables: data/profiles/.

## IMSRG(2) against emax (NN+3N, 128 threads, close binding, libsci-zen3)

| nucleus | emax | wall s | wall min | peak RSS GB | read s | HF+MBPT s | flow s | flow steps (so far) | N_Omega | s per op transform | job | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ca48 | 6 | 66 | 1.1 | 1.7 | 8 | 9 | 40 | 91 | 16 | 4.5 | 63251424 | ok |
| Ca48 | 8 | 305 | 5.1 | 8.3 | 32 | 45 | 181 | 98 | 17 | 22.9 | 63251424 | ok |
| Ca48 | 10 | 1193 | 19.9 | 28.0 | 95 | 196 | 713 | 97 | 17 | 92.2 | 63251426 | ok |
| Ca48 | 12 | 3895 | 64.9 | 57.4 | 211 | 470 | 2560 | 97 | 17 | 321.8 | 63251428 | ok |
| Ca48 | 14 | - | - | - | 364 | 900 | - | 34 | - | - | 63251430 | running |
| O16 | 6 | 61 | 1.0 | 1.7 | 7 | 7 | 41 | 109 | 11 | 2.3 | 63251423 | ok |
| O16 | 8 | 280 | 4.7 | 8.3 | 31 | 33 | 192 | 104 | 11 | 11.0 | 63251423 | ok |
| O16 | 10 | 1105 | 18.4 | 27.9 | 95 | 132 | 787 | 103 | 11 | 43.1 | 63251425 | ok |
| O16 | 12 | 3795 | 63.2 | 57.3 | 220 | 338 | 2917 | 103 | 11 | 155.6 | 63251427 | ok |
| O16 | 14 | - | - | - | 362 | 698 | - | 40 | - | - | 63251429 | running |

Fitted power laws t = c * emax^p (log-log least squares; only completed runs):

| nucleus | emax range | points | p (wall) | p (flow) | p (peak RSS) |
|---|---|---|---|---|---|
| Ca48 | 6-12 | 4 | 5.87 | 5.97 | 5.18 |
| Ca48 | 8-12 | 3 | 6.28 | 6.52 | 4.80 |
| O16 | 6-12 | 4 | 5.94 | 6.12 | 5.12 |
| O16 | 8-12 | 3 | 6.42 | 6.70 | 4.80 |

## One-body density matrix (compute_obdm=true)

| run | emax | threads | runs/node | wall s | peak RSS GB | flow s | n transforms | density s | s per transform | job | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ca48_e8_obdm | 8 | 128 | 1 | 3596 | 8.3 | 180 | 190 | 3299 | 17.36 | 63251433 | ok |
| Ca48_e10_obdm | 10 | 128 | 1 | - | - | 712 | 322 | - | - | 63251435 | running |
| O16_e8_obdm_8x16_r0 | 8 | 16 | 8 | 1676 | 8.2 | 171 | 190 | 1372 | 7.22 | 63253433 | ok |
| O16_e8_obdm_8x16_r1 | 8 | 16 | 8 | 1699 | 8.2 | 171 | 190 | 1396 | 7.35 | 63253433 | ok |
| O16_e8_obdm_8x16_r2 | 8 | 16 | 8 | 1688 | 8.2 | 168 | 190 | 1389 | 7.31 | 63253433 | ok |
| O16_e8_obdm_8x16_r3 | 8 | 16 | 8 | 1692 | 8.2 | 169 | 190 | 1392 | 7.33 | 63253433 | ok |
| O16_e8_obdm_8x16_r4 | 8 | 16 | 8 | 1677 | 8.2 | 171 | 190 | 1376 | 7.24 | 63253433 | ok |
| O16_e8_obdm_8x16_r5 | 8 | 16 | 8 | 1701 | 8.2 | 171 | 190 | 1399 | 7.36 | 63253433 | ok |
| O16_e8_obdm_8x16_r6 | 8 | 16 | 8 | 1698 | 8.3 | 168 | 190 | 1399 | 7.36 | 63253433 | ok |
| O16_e8_obdm_8x16_r7 | 8 | 16 | 8 | 1678 | 8.2 | 170 | 190 | 1377 | 7.25 | 63253433 | ok |
| O16_e8_obdm | 8 | 128 | 1 | 1827 | 8.3 | 193 | 190 | 1551 | 8.16 | 63251431 | ok |
| O16_e10_obdm_8x16_r0 | 10 | 16 | 8 | - | - | 875 | 322 | - | - | 63253435 | running |
| O16_e10_obdm_8x16_r1 | 10 | 16 | 8 | - | - | 872 | 322 | - | - | 63253435 | running |
| O16_e10_obdm_8x16_r2 | 10 | 16 | 8 | - | - | 880 | 322 | - | - | 63253435 | running |
| O16_e10_obdm_8x16_r3 | 10 | 16 | 8 | - | - | 879 | 322 | - | - | 63253435 | running |
| O16_e10_obdm_8x16_r4 | 10 | 16 | 8 | - | - | 876 | 322 | - | - | 63253435 | running |
| O16_e10_obdm_8x16_r5 | 10 | 16 | 8 | - | - | 880 | 322 | - | - | 63253435 | running |
| O16_e10_obdm_8x16_r6 | 10 | 16 | 8 | - | - | 878 | 322 | - | - | 63253435 | running |
| O16_e10_obdm_8x16_r7 | 10 | 16 | 8 | - | - | 878 | 322 | - | - | 63253435 | running |
| O16_e10_obdm_4x32_r0 | 10 | 32 | 4 | - | - | 761 | 322 | - | - | 63253434 | running |
| O16_e10_obdm_4x32_r1 | 10 | 32 | 4 | - | - | 756 | 322 | - | - | 63253434 | running |
| O16_e10_obdm_4x32_r2 | 10 | 32 | 4 | - | - | 762 | 322 | - | - | 63253434 | running |
| O16_e10_obdm_4x32_r3 | 10 | 32 | 4 | - | - | 748 | 322 | - | - | 63253434 | running |
| O16_e10_obdm | 10 | 128 | 1 | - | - | 792 | 322 | - | - | 63251432 | running |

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
| 10 | 16x8 | 16 | 2507 | 2554 | 22.6 | 445.6 | 63254508 | ok |
| 12 | 2x64 | 2 | 3781 | 3784 | 1.9 | 114.4 | 63254075 | ok |
| 12 | 4x32 | 4 | - | - | - | - | 63254076 | running |

## Basis construction (HF + MP2 natural orbitals, then IMSRG(2) in the truncated space)

| nucleus | basis | emax (basis) | emax_imsrg | wall s | peak RSS GB | read s | HF+MBPT+NAT+trunc s | flow s | E (MeV) | job | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ca48 | NAT | 14 | 10 | 2557 | 76.9 | 356 | 1104 | 908 | -415.707 | 63251961 | ok |
| O16 | HF | 14 | 10 | 1836 | 76.9 | 366 | 630 | 739 | -124.348 | 63251962 | ok |
| O16 | NAT | 12 | 8 | 841 | 57.2 | 205 | 443 | 164 | -126.984 | 63251954 | ok |
| O16 | NAT | 12 | 10 | 1469 | 57.3 | 210 | 446 | 715 | -127.029 | 63251955 | ok |
| O16 | NAT | 14 | 8 | 1385 | 76.9 | 353 | 825 | 162 | -126.988 | 63251956 | ok |
| O16 | NAT | 14 | 10 | 2021 | 76.9 | 356 | 835 | 725 | -127.034 | 63251958 | ok |
| O16 | NAT | 16 | 8 | 2531 | 96.7 | 585 | 1666 | 166 | -126.975 | 63251959 | ok |
| O16 | NAT | 16 | 10 | 3247 | 96.7 | 581 | 1717 | 770 | -127.035 | 63251960 | ok |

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


# Not measured

(pending)
