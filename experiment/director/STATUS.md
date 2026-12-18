On track: yes at hour 21, because all milestones up to hour 72 are met; the brake is the regular CPU queue (about 7 h wait, 45 jobs pending), not the budget.

Cycle 2, 2026-12-18T10:07Z.
- Result so far: IMSRG(2)-density orbitals change energy errors by less than 10% against MP2 orbitals (40Ca, 48Ca, EM1.8/2.0; F-Q2-002, likely).
- Top risks: wrong numbers in finished runs at emax 9 or more (D1's crashF decides); Q3's three-body truncation is not converged; the transform at e_big > e_dens is untested.
- Steering applied: perturbative triples are out of the charter, the directives, and the report's verdicts.
- Directives: Q2 extracts its hard-interaction runs and gets one small frozen-orbital set; Q3 reads the Omega-splitting test first; D1 adds a GPU build; D2 closes; Q4 corrects F-Q4-008 (numbers confirmed, wording not).
- Budget unchanged: CPU 548 of 3200, GPU 44 of 15000.
- Next cycle: crashF and xform3 results, start of Q5, D2 closed.
