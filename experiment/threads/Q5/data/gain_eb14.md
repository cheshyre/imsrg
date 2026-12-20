Derived from data/gain_eb14.csv by tools/gain_eb14.py (EM1.8/2.0, hw 16, e_big 14). Differences in keV (E) and fm (Rch); negative E difference = lower energy. Error = value - B0 reference at emax 14. B5h/B4 read the IMSRG(2) density of e_dens 10.

(a),(b): energy differences in keV.

| Nucleus | E(B5h)-E(B2) es6 | es8 | E(B4)-E(B1) es6 | es8 | E(B2,10)-E(B2,8) | E(B1,10)-E(B1,8) |
|---|---|---|---|---|---|---|
| O16 | -33 | -40 | -35 | -37 | -55 | -46 |
| Ca40 | 80 | -57 | 161 | 36 | -1266 | -1241 |
| Ca48 | 100 | -8 | 340 | 226 | -2255 | -2220 |

(c) Rch differences in fm (the difference of the errors equals the difference of Rch):

| Nucleus | R(B5h)-R(B2) es6 | es8 | R(B4)-R(B1) es6 | es8 | R(B2,10)-R(B2,8) | R(B1,10)-R(B1,8) |
|---|---|---|---|---|---|---|
| O16 | 0.00070 | 0.00086 | 0.00019 | 0.00067 | -0.00042 | 0.00013 |
| Ca40 | 0.00496 | 0.00024 | 0.00172 | -0.00202 | 0.00224 | 0.00393 |
| Ca48 | 0.00479 | 0.00052 | 0.00319 | -0.00083 | 0.00484 | 0.00532 |

Errors against B0 (E in keV, Rch in fm):

| Nucleus | E err B2,8 | B5h,8 | B2,10 | Rch err B2,8 | B5h,8 | B2,10 |
|---|---|---|---|---|---|---|
| O16 | 201 | 161 | 147 | -0.00146 | -0.00060 | -0.00188 |
| Ca40 | 1754 | 1697 | 488 | -0.00487 | -0.00463 | -0.00263 |
| Ca48 | 2880 | 2873 | 625 | -0.00805 | -0.00753 | -0.00321 |

Density gain = X(B5h,8)-X(B2,8); e_small gain = X(B2,10)-X(B2,8). Positive E difference = higher energy.
Missing: B3 at e_small 10 (rc 139) for O16, Ca40, Ca48 in runs/Q4/b3h2/*_B3_eb14_es10, not used here. O16 B2 at e_small 12 absent from nat12.

## args.txt comparison (word by word)

- B2 (runs/Q4/h1nat/em1820_o16_B2_eb14_es8) vs B5h (runs/Q4/b45/em1820_o16_B5h_d10_eb14_es8): only intended differences (NAT_density_file, NAT_density_basis, NAT_density_transform, NAT_density_emax added; intfile, flowfile). Same A, 2bme, 3bme, hw, emax 14, emax_imsrg 8, method, Operators, basis=NAT, use_HF_reference_in_NAT.
- B2 vs reference B0 (runs/Q4/ref14/em1820_o16_B0_e14): basis=HF instead of NAT, no emax_imsrg, no use_HF_reference_in_NAT, intfile, flowfile. Nothing else.
- Correction by the checker: the 40Ca and 48Ca B0 references used builds/e0f6d48, not the baseline; only 16O was inspected here.
- Builds (from time.txt command line), 16O: B2 and B0 use builds/libsci-zen3/imsrg++; B5h uses builds/43f9269/libsci-zen3/imsrg++. Different path; identity of the code not checked. CPU pinning also differs: B2 and B5h taskset 0-31,128-159, B0 reference 0-127,128-255.
