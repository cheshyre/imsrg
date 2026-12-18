# Task D2-8-AJ: Queue set real4: storage cut against projection reference with the real interaction in a truncated natural-orbital space

Do this now: `cat /pscratch/sd/h/heinzm/nat-study/runs/D1/dset/D1_e8_s4/args.txt && grep -n occ_nat_imsrg /pscratch/sd/h/heinzm/nat-study/runs/D1/dset/D1_e8_s4/out.txt`.

Thread D2, cycle 8, task 3 of 3 in this cycle. Time: about 25 minutes of your work. Node-hours: at most 1.5 (cpu-8x16, 01:30:00).

Background: all D2 checks so far use the Minnesota potential with emax = emax_imsrg. Q3 will use EM1.8/2.0 NN+3N with natural orbitals truncated to a smaller IMSRG space. Parameters: /pscratch/sd/h/heinzm/nat-study/products/D2/USAGE.md. Metrics (src/ThreeBodyCut.cc in /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/proj): occnat keeps a triple if the product of |n|(1-|n|) >= eps; thesis uses |n| for particles and 1-|n| for holes; n = occ_nat of the large space.

## Steps

1. From the occ_nat_imsrg lines of D1_e8_s4 (EM1.8/2.0, 16O, NAT 8 -> 4) compute, with a short script tools/pick_eps.py, how many orbit triples p<=q<=r with every e <= 3 and sum e <= 8 are kept as a function of eps, for occnat and for thesis (1e-2 to 1e-10, every half decade). Put the table into RESULT.md.
2. Choose eps_a (occnat, about 30 to 50% kept), eps_b (occnat, about 70 to 90% kept), and eps_t (thesis, 40 to 80% kept, a list that differs from both occnat lists). If no thesis eps gives a list that differs, say so and take the eps closest to 60%.
3. Write data/real4-runs.txt in the format of data/lowE3f-runs.txt. Common arguments: those of runs/D1/dset/D3_e8_s4/args.txt with `scratch=AUTO`, `Operators=Rp2`, emax_3body_imsrg=3, e3max_imsrg=8, threebody_cut_write=kept.txt, and WITHOUT the arguments NAT_occ_imsrg, OccNat3Cut, intfile, flowfile (build 97a9ca8 has no NAT_occ_imsrg). Eight runs: `r-none` (no threebody_cut, no threebody_cut_write); `s-r-occA`/`j-r-occA` (occnat eps_a), `s-r-occB`/`j-r-occB` (occnat eps_b), `s-r-the`/`j-r-the` (thesis eps_t), where j-* adds threebody_projection=true; `s-r-dE4` (threebody_cut=dE threebody_cut_eps=4).
4. Submit: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread D2 --name real4 --layout cpu-8x16 --build /pscratch/sd/h/heinzm/nat-study/builds/97a9ca8/libsci-zen3/imsrg++ --runs <absolute path of data/real4-runs.txt> --time 01:30:00`.

## Done when

`nat.py runs --thread D2 --name real4` lists 8 runs, and RESULT.md has the eps table and the three chosen values.

## Write

`tasks/D2-8-AJ/RESULT.md` (form: experiment/framework/templates/RESULT.md), tools/pick_eps.py, data/real4-runs.txt, all under /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2. Do not commit.

## If something is off

- The occ_nat_imsrg lines are missing or unreadable → use eps 1e-4, 1e-6 (occnat) and 1e-5 (thesis), say so, and submit.
- nat.py refuses → copy its reason into RESULT.md and stop.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
