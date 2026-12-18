# Parked items of thread D1

- 2026-12-17 In the hybrid basis (`UseHFForHoleStates`), `Occ`/`occ_nat` keep the eigenvalues of the original NAT orbits, not the occupations of the orthogonalized orbits (knowledge/nat-construction.md, "Hybrid"; derived from code, not tested). Matters for (d) and for OccNat3Cut with B2. Cost: one code read + one 8->6 run (~0.4 node-h). Taken up under charter item (d), not before.
- 2026-12-17 F-D1-003: OccNat3Cut in truncated IMSRG spaces sees occ_nat = 0/1 (code reading). Not parked: it is charter item (d) and is followed now (cards D1-2-C, D-set). Other threads are told once a run confirms it.
- 2026-12-17T23:10Z Perturbative triples (pert_triples_omega=bch, build 0fb82ab, CHECK passed; validation set tasks/D1-4-C/trival.runs, 8 runs cpu-8x16, ~0.34 node-h). Parked by Matthias's steering: needs a single Magnus operator (Omega never split); taken up only when crash, transform, and Q2/Q3/Q4 requests are done.
