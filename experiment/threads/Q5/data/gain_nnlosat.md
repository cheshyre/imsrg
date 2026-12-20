Derived from data/gain_nnlosat.csv by tools/gain_nnlosat.py (NNLOsat, hw 16, e_big 14). Each cell: dE in keV / dRch in 1e-4 fm (first minus second; negative dE = lower energy). Where two runs of one case exist, the first listed in the csv order (intnat, b3h2, hard10, hard12, ca40h) is used in the tables; both are listed below.


### (a) density at equal e_dens 10

| Nucleus | B4-B1d es6 | B4-B1d es8 | B5h-B2d es6 | B5h-B2d es8 | B5f-B3d es6 | B5f-B3d es8 |
|---|---|---|---|---|---|---|
| O16 | -1389 / -57.3 | -142 / -16.1 | -1513 / -116.5 | -85 / +62.1 | -389 / -106.5 | -232 / -45.3 |
| Ca40 | -8197 / -214.9 | -2247 / -108.3 | -7304 / -166.0 | -1593 / -17.0 | -2633 / -203.5 | -1403 / -119.5 |

### (b) density space, e_dens 10 minus 14

| Nucleus | B1d-B1 es6 | B1d-B1 es8 | B2d-B2 es6 | B2d-B2 es8 | B3d-B3 es6 | B3d-B3 es8 |
|---|---|---|---|---|---|---|
| O16 | -414 / -75.6 | +625 / +48.9 | -343 / +101.2 | +528 / +87.9 | +492 / -19.2 | +703 / +75.7 |
| Ca40 | +457 / -137.1 | +401 / -66.8 | +274 / +44.7 | +418 / +117.1 | +1538 / -48.3 | +1609 / +47.4 |

### (c) density as used in practice

| Nucleus | B4-B1 es6 | B4-B1 es8 | B5h-B2 es6 | B5h-B2 es8 | B5f-B3 es6 | B5f-B3 es8 |
|---|---|---|---|---|---|---|
| O16 | -1804 / -132.9 | +483 / +32.8 | -1856 / -15.3 | +443 / +150.0 | +103 / -125.7 | +471 / +30.4 |
| Ca40 | -7740 / -352.0 | -1846 / -175.1 | -7030 / -121.3 | -1176 / +100.1 | -1096 / -251.8 | +206 / -72.1 |

### (d) steps in e_small (larger minus smaller)

| Nucleus | B1 es8-es6 | B1 es10-es8 | B1 es12-es10 | B2 es8-es6 | B2 es10-es8 | B2 es12-es10 | B3 es8-es6 | B3 es10-es8 | B3 es12-es10 | B1d es8-es6 | B2d es8-es6 | B3d es8-es6 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O16 | -4231 / -87.5 | -388 / -11.1 | -31 / -0.8 | -4798 / -265.5 | -418 / -13.4 | -32 / +0.1 | -2952 / -134.4 | -278 / -17.7 | -28 / -5.7 | -3192 / +37.0 | -3927 / -278.8 | -2741 / -39.5 |
| Ca40 | -45782 / -204.7 | -11362 / -53.3 | -1506 / -3.0 | -45825 / -470.0 | -11525 / -78.5 | -1513 / +5.8 | -42170 / -360.4 | -9989 / -37.0 | -1386 / +3.3 | -45839 / -134.4 | -45681 / -397.6 | -42098 / -264.7 |

### (e) cost, CPU node-hours per run (layout cpu-4x32, share 0.25; measured wall)

| Nucleus | Basis | es6 | es8 | es10 | es12 |
|---|---|---|---|---|---|
| O16 | B1 | 0.2406 | 0.2494 | 0.2990 | 0.5059 |
| O16 | B2 | 0.2291 | 0.2439 | 0.2925 | 0.4914 |
| O16 | B3 | 0.2327 | 0.2395 | 0.2978 | 0.4915 |
| O16 | B1d | 0.1734 | 0.1845 | - | - |
| O16 | B2d | 0.1780 | 0.1939 | - | - |
| O16 | B3d | 0.1799 | 0.1939 | - | - |
| O16 | B4 | 0.1742 | 0.1825 | - | - |
| O16 | B5h | 0.1802 | 0.1894 | - | - |
| O16 | B5f | 0.1781 | 0.1888 | - | - |
| Ca40 | B1 | 0.2727 | 0.2965 | 0.3633 | 0.6203 |
| Ca40 | B2 | 0.2728 | 0.2842 | 0.3557 | 0.5990 |
| Ca40 | B3 | 0.2787 | 0.2858 | 0.3685 | 0.6213 |
| Ca40 | B1d | 0.2076 | 0.2037 | - | - |
| Ca40 | B2d | 0.2138 | 0.2118 | - | - |
| Ca40 | B3d | 0.1998 | 0.2113 | - | - |
| Ca40 | B4 | 0.1939 | 0.2025 | - | - |
| Ca40 | B5h | 0.2017 | 0.2161 | - | - |
| Ca40 | B5f | 0.1993 | 0.2158 | - | - |

Cost of the e_dens 10 IMSRG(2) density (B0 HF, NNLOsat, e_big 10; from data/density_costs.csv; GPU, not CPU; no CPU run of this density exists in the file):

| Nucleus | set | layout | wall s | GPU node-hours |
|---|---|---|---|---|
| O16 | hard10gpu | gpu-shared-1x16 | 6079.0 | 0.422 |
| Ca40 | hard10gpuCa | gpu-shared-1x16 | 10254.0 | 0.712 |

The cost of the MP2 density at e_dens 10 (runs/Q1/mp2e10h) is not in density_costs.csv: not tabulated here.


### Runs of one case that exist twice (E keV, Rch 1e-4 fm, node-hours)


### Missing or failed

- missing: none
- rc 139: /pscratch/sd/h/heinzm/nat-study/runs/Q4/intnat/nnlosat_o16_B1_eb14_es10
- rc 139: /pscratch/sd/h/heinzm/nat-study/runs/Q4/intnat/nnlosat_o16_B2_eb14_es10

### args.txt comparison (tokens differing between runs of one nucleus)

- o16: NAT_density_basis (allowed, 2 values)
- o16: NAT_density_emax (allowed, 2 values)
- o16: NAT_density_file (allowed, 3 values)
- o16: NAT_density_transform (allowed, 2 values)
- o16: NAT_frozen (UNEXPECTED, 2 values)
- o16: emax_imsrg (allowed, 4 values)
- o16: flowfile (allowed, 24 values)
- o16: intfile (allowed, 24 values)
- o16: use_HF_reference_in_NAT (UNEXPECTED, 2 values)
- ca40: NAT_density_basis (allowed, 2 values)
- ca40: NAT_density_emax (allowed, 2 values)
- ca40: NAT_density_file (allowed, 3 values)
- ca40: NAT_density_transform (allowed, 2 values)
- ca40: NAT_frozen (UNEXPECTED, 2 values)
- ca40: emax_imsrg (allowed, 4 values)
- ca40: flowfile (allowed, 24 values)
- ca40: intfile (allowed, 24 values)
- ca40: use_HF_reference_in_NAT (UNEXPECTED, 2 values)
