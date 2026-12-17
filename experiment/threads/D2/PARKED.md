# Parked items of D2

- F-D2-002 (comm231ss tests the wrong orbitals for c,d): quantify with the existing cut vs the projection reference once projection mode exists; cost about 0.1 node-hours (16O Minnesota emax 3, two runs). Part of the check-2 diagnostic, so not extra cost.
- count3b.py dE rule (assumption d) disagrees with the code's dE list (1849 vs 1474 kets at dE2, emax 3; F-D2-006 checker). Fix to the code's definition; cost 0 node-hours, one card.
- Which side (m-scheme accessor GetMschemeMatrixElement_3b or the J-scheme commutators) is wrong on 3-body kets with repeated orbits (F-D2-007). Cost: code reading ~1 worker hour + one shared unit job (0.03 node-hours). Parked 2026-12-17 cycle 5.
