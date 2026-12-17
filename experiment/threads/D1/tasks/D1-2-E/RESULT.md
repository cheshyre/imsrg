Done: wrote BUILD, USAGE.md, TESTS.md in /pscratch/sd/h/heinzm/nat-study/products/D1 for build e8c2cef (T5 passed, all dE0 = 0.000000000).

Task D1-2-E. Done check: pass (cat BUILD prints one existing path; USAGE.md has an example line for NAT_write_density, NAT_density_file, NAT_density_basis).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| dE0 read-write, read-baseline, write-baseline (4 cases) | 0.000000000 | measured | /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/data/t5.csv |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/products/D1/BUILD, /pscratch/sd/h/heinzm/nat-study/products/D1/USAGE.md, /pscratch/sd/h/heinzm/nat-study/products/D1/TESTS.md, /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-2-E/RESULT.md.

Not done or not verified: parameter meanings read from code (HFMBPT.cc, Parameters.hh) and knowledge notes, not run; NAT_density_basis=HO is untested.

Notes: the card's read example (R_B2_e8_s6) reads the density written by W_B1_e8_s6 (B1 into B2); noted in USAGE.md. Later-build lines taken from git log and Parameters.hh of the density-io checkout.

Next: run NAT_density_basis=HO once to test it, or move on to the untested later-build parameters.
