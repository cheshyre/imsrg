Done: 9 of 10 N7 (6,9) runs have rc 0 and pass all checks; B3 e6 (6,9) is unfinished (running, last flow row s=11.34280, E=-266.436013352), so B3 has no e6 to e8 step. The step of dE_N7 from e6 to e8 at (6,9) is larger for B4 than for B1 by 0.0357 MeV in magnitude and larger for B5 than for B2 by 0.0365 MeV.

Task Q3-28-B. Done check: pass (T/data/ca69_cycle28.csv exists; tables below). Whole-card caveat: B3 e6 (6,9) unfinished.

All values in MeV, default splitting, E = last "Core Energy" of out.txt. Kind: measured for run energies; derived for differences. Partners: IMSRG(2) in R/q3-ca-nnlo2/i2-Ca40sat-<B>x10-e<e>; (4,9) N7 in R/q3-ca-nnlo2/n7-Ca40sat-<B>x10-e<e>-t4-E9; (6,9) N7 in R/q3-ca-69/n7-Ca40sat-<B>x10-e<e>-t6-E9 (R = /pscratch/sd/h/heinzm/nat-study/runs/Q3). Source of all numbers: T/data/ca69_cycle28.csv (derived from those out.txt files by T/tools/cycle28_ca69.py).

Step 2: (6,9) table (derived)

| Basis | dE_N7 e6 | dE_N7 e8 | step dE_N7 e6->e8 | step E(IMSRG(2)) | step E(N7) |
|---|---|---|---|---|---|
| B1 | 6.109919 | 5.786616 | -0.323303 | -45.838495 | -46.161798 |
| B4 | 6.503932 | 6.144931 | -0.359001 | -39.888504 | -40.247505 |
| B2 | 6.064010 | 5.859016 | -0.204994 | -45.936679 | -46.141673 |
| B5 | 6.453598 | 6.212092 | -0.241506 | -40.146952 | -40.388458 |
| B3 | unfinished | 5.987574 | n/a | n/a | n/a |

|step(B4)| - |step(B1)| = 0.035698 (derived); |step(B5)| - |step(B2)| = 0.036512 (derived).
Same at (4,9), for comparison: |step(B4)| - |step(B1)| = 0.158116 - 0.124264 = 0.033852; |step(B5)| - |step(B2)| = 0.106363 - 0.064692 = 0.041671 (derived). (4,9) steps of dE_N7: B1 -0.124264, B4 -0.158116, B2 -0.064692, B5 -0.106363, B3 -0.100474.

Step 3: truncation step (4,9) -> (6,9) of dE_N7 (derived)

| Basis | e6 | e8 |
|---|---|---|
| B1 | 2.453480 | 2.254441 |
| B4 | 2.653945 | 2.453060 |
| B2 | 2.411324 | 2.271022 |
| B5 | 2.508185 | 2.373042 |
| B3 | unfinished | 2.296301 |

Ratio B4/B1: e6 1.0817, e8 1.0881. Ratio B5/B2: e6 1.0402, e8 1.0449 (derived).

Step 4: E(N7) differences (derived)

| Difference | (4,9) e6 | (6,9) e6 | (4,9) e8 | (6,9) e8 |
|---|---|---|---|---|
| B4 - B1 | -8.003304 | -7.802839 | -2.087165 | -1.888546 |
| B5 - B2 | -7.455584 | -7.358723 | -1.707528 | -1.605508 |

Beside them, dE_N7 differences: B4-B1 (4,9) 0.193548 / 0.159696 (e6/e8), (6,9) 0.394013 / 0.358315; B5-B2 (4,9) 0.292727 / 0.251056, (6,9) 0.389588 / 0.353076. E(IMSRG(2)) differences B4-B1: -8.196852 (e6), -2.246861 (e8); B5-B2: -7.748311, -1.958584 (the same at both spaces).

Step 5: checks (measured), 9 finished N7 (6,9) runs plus the 10 N7 (4,9) runs and 10 IMSRG(2) partners: all pass. Final ||eta|| < 1e-3 in every run (largest 9.987e-4, B5 e8 (6,9); several are within 2% of the limit: B4 e6 (6,9) 9.985e-4, B3 e6 I2 9.978e-4); "BCH_Transform not converged" count 0 in all; "Mass != Tr(rho)" count 0 in all; EHF = -94.5768920 in all. B3 e6 (6,9) not checked (unfinished).

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/tools/cycle28_ca69.py, /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/ca69_cycle28.csv, this file.

Not done or not verified: B3 e6 (6,9) and everything that needs it (B3 e6->e8 step, B3 truncation step at e6).

Notes: The eta norms are close to the 1e-3 threshold in most runs (the flow stops on it), so the pass is by construction of the stop criterion.

Next: rerun the script after job 63601149 finishes B3 e6 (limit about 2026-12-22T10:22Z) to complete the B3 rows.
