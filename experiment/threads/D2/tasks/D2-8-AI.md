# Task D2-8-AI: Queue set e3proj: native emax_3body_imsrg / e3max_imsrg truncation against the same truncation given as a list in a larger three-body space

Do this now: `cd /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2 && head -20 data/lowE3f-runs.txt && sed -n 1,80p tools/count3b.py`.

Thread D2, cycle 8, task 2 of 3 in this cycle. Time: about 25 minutes of your work. Node-hours: at most 0.75 (cpu-8x16, 00:45:00).

Background: check 2 for emax_3body/E3max. A truncation is a list of kept orbit triples. The native truncation must equal the projection reference with that list in a larger three-body space. List files have lines "p q r", sorted orbit indices of the IMSRG model space (all_orbits order; same emax = same indices). Parameters are explained in /pscratch/sd/h/heinzm/nat-study/products/D2/USAGE.md.

## Steps

1. Write tools/make_e3lists.py, which writes into /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/data/lists/: `e3_E6.txt` (emax 3: all triples p<=q<=r with every e=2n+l <= 3 and e_p+e_q+e_r <= 6), `e3_b2.txt` (emax 3: every e <= 2, sum <= 6), `e4_b2.txt` (emax 4: every e <= 2, sum <= 6). Use the orbit order of tools/count3b.py.
2. Verify the index order against a kept list written by the code: every triple of runs/D2/chk2/s-e3-dE2/kept.txt must satisfy the dE rule with your indices (reuse count3b's rule), and likewise runs/D2/chk2/s-e4-e3b2-dE2/kept.txt at emax 4. Report the counts.
3. Write data/e3proj-runs.txt (format of data/lowE3f-runs.txt, common arguments identical: Minnesota, O16, N7, Operators=Rp2, scratch=AUTO). Use absolute list paths. Runs:
   - `j-q-e3-E6`: emax=3 emax_3body_imsrg=3 e3max_imsrg=9 threebody_cut=file threebody_cut_file=<e3_E6> threebody_projection=true
   - `s-q-e3-E6`: the same without threebody_projection
   - `j-q-nat3-E6`: as j-q-e3-E6 with basis=NAT
   - `j-q-e3-b2`, `s-q-e3-b2`: emax=3 emax_3body_imsrg=3 e3max_imsrg=9 with list e3_b2, with and without projection
   - `n-q-e3-b2`: emax=3 emax_3body_imsrg=2 e3max_imsrg=6, no threebody_cut
   - `j-q-e4-b2`: emax=4 emax_3body_imsrg=3 e3max_imsrg=9 with list e4_b2, projection
   - `n-q-e4-b2`: emax=4 emax_3body_imsrg=2 e3max_imsrg=6, no threebody_cut
   The native partners at e3max 6 are l-e3-none and l-nat3-none of set lowE3f: confirm in data/lowE3f-runs.txt that they have emax=3 emax_3body_imsrg=3 e3max_imsrg=6 and no cut.
4. Submit: `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py bundle --thread D2 --name e3proj --layout cpu-8x16 --build /pscratch/sd/h/heinzm/nat-study/builds/97a9ca8/libsci-zen3/imsrg++ --runs <absolute path of data/e3proj-runs.txt> --time 00:45:00`.

## Done when

`nat.py runs --thread D2 --name e3proj` lists 8 runs, and the index check of step 2 has 0 violations.

## Write

`tasks/D2-8-AI/RESULT.md` (form: experiment/framework/templates/RESULT.md), tools/make_e3lists.py, data/lists/*.txt, data/e3proj-runs.txt, all under /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2. Do not commit.

## If something is off

- Step 2 has violations → do not submit; report the first three and stop.
- l-e3-none does not have the stated settings → add the missing native run in place of s-q-e3-b2 and say so.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
