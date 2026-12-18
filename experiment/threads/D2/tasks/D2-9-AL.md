# Task D2-9-AL: Write tools/check2.py, which compares storage, projection and native runs of a set and prints the check-2 table

Do this now: `cd /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2 && cat tools/extract.py tools/check5.py && head -3 data/chk2.csv`.

Thread D2, cycle 9, task 2 of 2 in this cycle. Time: about 20 minutes of your work. Node-hours: 0.

Background: check 2 compares a storage-cut run (name contains `s-`) with its projection reference (same name with `j-`), and for set e3proj also with a native truncation (`n-`). The pending sets are chk2b, fix9, fix9s, lowE3f, n7e4, e3proj, real4 and prodreg; their run lists are data/<set>-runs.txt.

## Steps

1. Write tools/check2.py `<set dir>...`. For each run directory read from the raw files: rc, the last flow line's E0 (9 decimals), Rp2_IMSRG, number of flow steps, whether the flow converged (eta criterion reached), the largest printed ||Eta_3|| and ||Omega_3|| over the flow, the kept-triple and element counts, maxRSS, and the md5 of kept.txt. Use tools/extract.py's parsing where it exists.
2. Pair runs by name: `s-X` with `j-X`, also with a set prefix (`f-s-X` with `f-j-X`, `g-s-X` with `g-j-X`), and `n-X` with `j-X`. Print CSV, one row per pair: set, pair, E_s, E_j, dE, Rp2_s, Rp2_j, dRp2, steps_s, steps_j, conv_s, conv_j, max_eta3, max_omega3, elements_s, elements_j, rss_s, rss_j, same_list (yes/no from md5, blank without kept.txt), same_args (yes if the two args.txt differ only in threebody_projection, scratch, intfile, flowfile), class. class = TRIVIAL if max ||Eta_3|| is 0 on both sides, otherwise PASS if |dE| <= 1e-8 and |dRp2| <= 1.5e-6, otherwise FAIL; MISSING if one side is absent or rc != 0.
3. Test on runs/D2/chk2 and write data/check2-chk2.csv. The E and Rp2 columns must reproduce the table of findings/F-D2-008.md.

## Done when

`python3 tools/check2.py /pscratch/sd/h/heinzm/nat-study/runs/D2/chk2` gives 8 pairs with the F-D2-008 numbers: FAIL for e3-dE4, nat3-occnat1e-6 and nat3-thesis1e-6 (Rp2 differs by 1.77e-4), TRIVIAL for the other five; and it runs without an exception on the not yet started set runs/D2/fix9 (all MISSING).

## Write

`tasks/D2-9-AL/RESULT.md` (form: experiment/framework/templates/RESULT.md), tools/check2.py, data/check2-chk2.csv, all under /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2. Do not commit.

## If something is off

- A chk2 pair has a class other than expected → report the numbers as they are, do not tune the thresholds.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
