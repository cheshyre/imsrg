# Result Q5-5-A

The NNLOsat e_big 14 table (O16, Ca40; hw 16) is built from 50 run directories (48 with rc 0, 2 with rc 139, nothing missing), and the checks agree: at e_small 8 the IMSRG(2) density at e_dens 10 lowers E by 85 to 2247 keV against the MP2 density at e_dens 10 (a), while one step in e_small from 8 to 10 lowers E by 278 to 418 keV (O16) and 9989 to 11525 keV (Ca40) at +0.05 to +0.12 node-hours (d, e).

Files: `L/tools/gain_nnlosat.py`, `L/data/gain_nnlosat.csv`, `L/data/gain_nnlosat.md` (full tables). All numbers derived from out.txt "Core Energy", Rp2_IMSRG, time.txt (measured); node-hours = 0.25 x wall (derived, layout cpu-4x32 in all job scripts of these sets).

Each cell: dE keV / dRch 1e-4 fm, first minus second (negative = lower E). Settings equal within each pair: e_big 14, hw 16, emax_imsrg, interaction files.

(a) density at equal e_dens 10 (measured, derived differences)

| Nuc | B4-B1d es6 | es8 | B5h-B2d es6 | es8 | B5f-B3d es6 | es8 |
|---|---|---|---|---|---|---|
| O16 | -1389 / -57.3 | -142 / -16.1 | -1513 / -116.5 | -85 / +62.1 | -389 / -106.5 | -232 / -45.3 |
| Ca40 | -8197 / -214.9 | -2247 / -108.3 | -7304 / -166.0 | -1593 / -17.0 | -2633 / -203.5 | -1403 / -119.5 |

(b) density space, e_dens 10 minus 14 (MP2 density)

| Nuc | B1d-B1 es6 | es8 | B2d-B2 es6 | es8 | B3d-B3 es6 | es8 |
|---|---|---|---|---|---|---|
| O16 | -414 / -75.6 | +625 / +48.9 | -343 / +101.2 | +528 / +87.9 | +492 / -19.2 | +703 / +75.7 |
| Ca40 | +457 / -137.1 | +401 / -66.8 | +274 / +44.7 | +418 / +117.1 | +1538 / -48.3 | +1609 / +47.4 |

(c) density as used in practice (IMSRG(2) e_dens 10 minus MP2 e_dens 14)

| Nuc | B4-B1 es6 | es8 | B5h-B2 es6 | es8 | B5f-B3 es6 | es8 |
|---|---|---|---|---|---|---|
| O16 | -1804 / -132.9 | +483 / +32.8 | -1856 / -15.3 | +443 / +150.0 | +103 / -125.7 | +471 / +30.4 |
| Ca40 | -7740 / -352.0 | -1846 / -175.1 | -7030 / -121.3 | -1176 / +100.1 | -1096 / -251.8 | +206 / -72.1 |

(d) e_small steps (larger minus smaller), B3 shown; B1, B2 and the d10 bases are in the .md

| Nuc | B3 8-6 | 10-8 | 12-10 | B3d 8-6 |
|---|---|---|---|---|
| O16 | -2952 / -134.4 | -278 / -17.7 | -28 / -5.7 | -2741 / -39.5 |
| Ca40 | -42170 / -360.4 | -9989 / -37.0 | -1386 / +3.3 | -42098 / -264.7 |

B1 and B2 O16 10-8: -388 and -418 keV; Ca40: -11362 and -11525 keV.

(e) CPU node-hours per run (measured wall x 0.25), B3

| Nuc | es6 | es8 | es10 | es12 |
|---|---|---|---|---|
| O16 | 0.233 | 0.240 | 0.298 | 0.492 |
| Ca40 | 0.279 | 0.286 | 0.369 | 0.621 |

Runs with the e_dens 10 density read in (B4/B5h/B5f, B1d..B3d), es6 and es8: 0.17 to 0.22 node-hours (O16 0.174 to 0.194, Ca40 0.194 to 0.216). Cost of the e_dens 10 IMSRG(2) density itself (GPU node-hours, density_costs.csv, hard10gpu*): O16 0.422, Ca40 0.712. No CPU run of that density is in the file; the MP2 e_dens 10 density cost (runs/Q1/mp2e10h) is not in the file and is not tabulated.

Checks (step 4, grep of out.txt and hand arithmetic): E(O16 B4 es6) = -122.548630, E(O16 B1d es6) = -121.159147, E(Ca40 B3 es8) = -314.598740, E(Ca40 B3 es12) = -325.974002, all equal to the csv. Differences: O16 B4-B1d es6 = -1.389483 MeV = -1389 keV (table agrees); Ca40 B3 es12-es10 = -325.974002 + 324.588224 = -1386 keV (agrees). Rch Ca40 B5f-B3d es8: 3.46650 - 3.47845 = -119.5e-4 fm (agrees); Rch from Rp2_IMSRG 11.391992 recomputed as 3.46650 (agrees).

Missing: none. Failed (rc 139): runs/Q4/intnat/nnlosat_o16_B1_eb14_es10 and nnlosat_o16_B2_eb14_es10; the same cases exist with rc 0 in runs/Q4/hard10, which the tables use. No case has two usable runs.

## Notes
- args.txt comparison: apart from the allowed keys, NAT_frozen and use_HF_reference_in_NAT differ (they are what define B1/B2/B3 hybrid, frozen and pure); not investigated.
- Cases at es10 exist only for B1..B3 (not d10 bases); es12 only B1..B3.
