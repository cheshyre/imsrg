Done: set trunc is prepared (3 writers, 18 readers, all.sh, check_c.py) and nothing was submitted; check_c.py reproduces T3 for R2_p1 and R2_n1 to 2.5e-8 and 3.1e-8 fm^2.

Task Q5-3-C. Done check: pass (bash -n ok; 3 writer + 18 reader dirs; word-by-word comparison shows only the named differences; 21 of 21 density files exist; test values match T3, transposed matrix differs).

| What | Value | Kind | Source file |
|---|---|---|---|
| check_c.py, rho = C gamma C^T, protons: trace / sum r^2 | 7.999999995 / 50.238949356 fm^2 | measured | check_c.py run on Q1/mp2e10/O16_EM1820_MP2_e10 matrix and Q1 B0_ebig10_edens10 OBDM |
| same, neutrons | 7.999999995 / 49.448693241 fm^2 | measured | same |
| T3 R2_p1 IMSRG; diff to check_c.py | 50.238949381; 2.5e-8 fm^2 | measured / derived | products/Q1/densities/O16_EM1820_B0_ebig10_edens10/checks.txt |
| T3 R2_n1 IMSRG; diff to check_c.py | 49.448693272; 3.1e-8 fm^2 | measured / derived | same |
| transposed matrix, protons / neutrons sum r^2 | 44.521248310 / 45.325174236 fm^2 (trace 7.999999995) | measured | check_c.py output |
| Differences writers vs Q1 edens8 input.txt line 2 (3 nuclei) | only emax_imsrg 8->4, compute_obdm removed, write_omega=true added, intfile, flowfile | measured | W/runs/Q5/trunc/w_*/args.txt |
| Differences readers vs Q4 b45 args (18) | only NAT_density_file, NAT_density_transform (writer's `<intfile>_Rank0C.mat`), NAT_density_emax=14, intfile, flowfile | measured | W/runs/Q5/trunc/em1820_*/args.txt |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q5/lead/experiment/threads/Q5/tools/gen_trunc.py, /pscratch/sd/h/heinzm/nat-study/threads/Q5/lead/experiment/threads/Q5/tools/check_c.py, /pscratch/sd/h/heinzm/nat-study/runs/Q5/trunc/ (w_{o16,ca40,ca48}_B2_eb14, 18 reader dirs em1820_<nl>_<B4|B5>_eb14_tb<8|10>_es<n>, all.sh), this file.

Not done or not verified: the writers were not run, so the name and location `w_<nl>_B2_eb14/w_<nl>_B2_eb14_Rank0C.mat` (run directory as cwd) is assumed from the card; the reader transform path in args.txt and the all.sh check rely on it. check_c.py was not run on a truncated-basis (emax 14) matrix.

Notes: the orbit order in check_c.py (N ascending; l descending; j2 descending, i.e. l+1/2 first; proton before neutron) was found from the OBDM file columns, and the script asserts it against every row. Reader order in all.sh: es 8 (tb10), then es 6 (tb8, tb10). Reader skip rule: transform matrix missing/empty or writer rc != 0 -> message, skipped. R2_p1 value in checks.txt is the sum over protons (not divided by Z).

Next: submit set trunc via nat.py (writers first), then run check_c.py on w_o16_B2_eb14's matrix against the edens8 density as a sanity check before reading results.
