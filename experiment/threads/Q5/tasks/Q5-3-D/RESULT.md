Done: compose.py passes its three offline tests and gen_comp.py wrote 42 run directories plus all.sh (bash -n passes); nothing submitted.

Task Q5-3-D. Done check: pass (tests a, b, c pass; bash -n ok; 42 dirs; args.txt differ from their Q4 sources only in intended keys; all inputs that exist before the job are present).

| What | Value | Kind | Source file |
|---|---|---|---|
| (a) zero-delta vs input, max abs difference (e10 as big, e8 as small, EM1820) | 9.99e-16 (limit 1e-10) | measured | W/runs/Q1/mp2e10/O16_EM1820_MP2_e10/*_MP2_OBDM.dat |
| (b) composite trace Z, N (IMSRG(2) e8 small) | 7.9999999957 each, total 15.9999999914, dev 8.6e-9 (limit 1e-7) | measured | P/O16_EM1820_B0_ebig8_edens8/*_OBDM.dat |
| (c) e8 block of (composite - MP2 e10) in HO vs (IMSRG2 - MP2) at e8, max abs difference | 4.9e-16 (limit 1e-10); scale of the difference 2.9e-2; change outside the e8 block 1.9e-17 | measured | same, plus W/runs/Q1/mp2e8/O16_EM1820_MP2_e8 |
| Smallest eigenvalue: zero-delta / composite | -2.2e-5 / -3.1e-7 | measured | compose.py output |
| Largest asymmetry; largest out-of-block element | 5.2e-17; 0 | measured | compose.py output |
| Run directories in W/runs/Q5/comp | 42 = 2 writers + 2 checks + 2 partners + 36 composite | measured | W/runs/Q5/comp |
| Python for all.sh | /opt/cray/pe/python/3.11.7/bin/python3 (numpy 1.24.4). Tests were run with /usr/bin/python3 (3.6, numpy 1.17.3); the 3.11 run gave the same printed numbers but the output file differs in some digit (cmp), so the 3.11 numbers for a and c were not recomputed | measured | - |

Args differences (word by word against W/runs/Q4/b45/<int>_o16_<B4|B5h|B5f>_d10_eb14_es<n>/args.txt; es 10 = es 8 line):
- Writers: emax_imsrg=4, NAT_write_density=true added, the four NAT_density_* keys removed, intfile/flowfile new.
- Checks (B4, es6): density file zd_<int>.dat, transform = writer C_HO2HF.mat, NAT_density_emax=14, intfile/flowfile.
- Partners (B3, es10): B4 line without NAT_density_*, with NAT_frozen=true, emax_imsrg=10.
- Composite: density file comp_<int>_ed<8|10>.dat, same transform, NAT_density_emax=14, emax_imsrg=10 for es10; C5 keeps use_HF_reference_in_NAT=true, C5f keeps NAT_frozen=true.
Missing now (made by the job): 2 writer C_HO2HF.mat, 2 zd_*.dat, 4 comp_*.dat in W/runs/Q5/comp/dens/. All other inputs (small MP2 densities and C matrices, IMSRG(2) densities, ME files) exist.

all.sh order: writers, 6 compose calls, checks + partners (4 at a time), gate (|check - known Core Energy| <= 5e-6 for both, else GATE_FAILED and exit 1; known values are read from the last "Core Energy" in out.txt of Q4/h1nat/em1820_o16_B1_eb14_es6 and Q4/intnat/nnlosat_o16_B1_eb14_es6), then 36 composite runs, es 8, 10, 6, NNLOsat first inside each.

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q5/lead/experiment/threads/Q5/tools/compose.py, .../tools/gen_comp.py, /pscratch/sd/h/heinzm/nat-study/runs/Q5/comp/ (42 run dirs, all.sh, empty dens/).

Not done or not verified: the direction of the C matrix (rho_HO = C rho_HF C^T, as the card says) is not independently verified; a diagonal check cannot tell the two directions apart and tests a to c do not depend on it. The gate and all.sh were not executed. The partner runs use the B4 line's Operators (as the Q4 B3 args were not copied).

Notes: the composite is not positive semidefinite in general: the e8 composite has min eigenvalue -3.1e-7 (zero-delta -2.2e-5, from MP2 itself). Python on the compute node is assumed to be present at /opt/cray (not checked there).

Next: submit all.sh through nat.py after the lead's review; first look at GATE_FAILED and the compose printouts.
