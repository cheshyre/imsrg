Done: 8 runs of set real4 submitted (job 63391337) with eps_a=1e-5 (occnat, 30.4% of 1420 triples kept), eps_b=1e-6 (occnat, 77.3%), eps_t=3.1623e-6 (thesis, 56.1%).

Task D2-8-AJ. Done check: pass (`nat.py runs --thread D2 --name real4` lists 8 runs, all pending).

Kept triples p<=q<=r, every e<=3 (20 orbits incl. isospin), sum e<=8, 1420 triples total. Derived by tools/pick_eps.py from the occ_nat_imsrg lines of /pscratch/sd/h/heinzm/nat-study/runs/D1/dset/D1_e8_s4/out.txt (measured input, derived counts). Hole/particle taken from the occ column (1 = hole); no valence orbits for O16.

```
orbits 20 triples 1420
eps kept_occnat frac_occnat kept_thesis frac_thesis same_list_as_occnat
0.01 0 0.000 0 0.000 True
0.00316 0 0.000 0 0.000 True
0.001 0 0.000 0 0.000 True
0.000316 4 0.003 4 0.003 True
0.0001 34 0.024 50 0.035 False
3.16e-05 154 0.108 182 0.128 False
1e-05 432 0.304 453 0.319 False
3.16e-06 778 0.548 797 0.561 False
1e-06 1098 0.773 1108 0.780 False
3.16e-07 1315 0.926 1320 0.930 False
1e-07 1396 0.983 1402 0.987 False
3.16e-08 1420 1.000 1420 1.000 True
1e-08 1420 1.000 1420 1.000 True
3.16e-09 1420 1.000 1420 1.000 True
1e-09 1420 1.000 1420 1.000 True
3.16e-10 1420 1.000 1420 1.000 True
1e-10 1420 1.000 1420 1.000 True
```

| What | Value | Kind | Source file |
|---|---|---|---|
| eps_a (occnat) | 1e-5, 432 kept, 30.4% | derived | tools/pick_eps.py on D1_e8_s4/out.txt |
| eps_b (occnat) | 1e-6, 1098 kept, 77.3% | derived | same |
| eps_t (thesis) | 10^-5.5 = 3.1623e-6, 797 kept, 56.1% | derived | same |
| thesis list differs from occnat | yes at every eps in 1e-4..1e-7 (at eps_t: 797 kept vs occnat 778 at the same eps; also differs in size from both occA and occB) | derived | same |

Jobs submitted: 63391337 (bundle real4, 8 runs, cpu-8x16, 01:30:00), runs in /pscratch/sd/h/heinzm/nat-study/runs/D2/real4.
Files written: tools/pick_eps.py, data/real4-runs.txt, tasks/D2-8-AJ/RESULT.md (all under /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2).

Not done or not verified: the runs have not started; the orbit-triple count in pick_eps.py is my reconstruction of the code's loop (orbits_3body_space_ with tz, E3max=8), not checked against a kept.txt. Common arguments taken from D3_e8_s4/args.txt as specified, plus emax_3body_imsrg=3 e3max_imsrg=8 as the card says.

Notes: the card's common args are from args.txt with emax_imsrg=4 kept; eps_t reads 3.1623e-6 (half-decade grid point 10^-5.5).

Next: when real4 finishes, compare s-r-* with j-r-* energies and Rp2 and the stored triple counts against r-none.
