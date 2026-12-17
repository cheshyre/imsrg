# Parked items of D2

- F-D2-002 (comm231ss tests the wrong orbitals for c,d): quantify with the existing cut vs the projection reference once projection mode exists; cost about 0.1 node-hours (16O Minnesota emax 3, two runs). Part of the check-2 diagnostic, so not extra cost.
- count3b.py dE rule (assumption d) disagrees with the code's dE list (1849 vs 1474 kets at dE2, emax 3; F-D2-006 checker). Fix to the code's definition; cost 0 node-hours, one card. DONE cycle 5 (D2-5-Y, data/count3b-dE.csv: 0 differing triples).
- Which of three (m-scheme accessor, J-scheme commutators, or UnitTest::RandomOp input on repeated-orbit kets) causes the m-scheme failures with repeated-orbit kets (F-D2-007); test: random op built consistently (m-scheme generated, projected) or a repeated-particle-only list. Cost: code reading ~1 worker hour + one shared unit job (0.03 node-hours). Parked 2026-12-17 cycle 5.
