On track: yes at hour 118, because every milestone to hour 132 is met (Q1, Q2, Q3, Q4, D1, D2 final; Q3 ahead of hour 192) and Q5 closes on 2026-12-23; the weak point stays the unconverged three-body truncation.

Cycle 9, 2026-12-22.
- New: D-003 addendum of cycle 9. Withdrawal tests of the IMSRG(3) route pass (q3-nnlo-89 B3 -0.043, unsplit B3 +0.031, e_big 14 miss 0.117 MeV), but at 40Ca (6,9) the B3 step e6 -> e8 is 0.275 MeV (checker: confirmed, not resolved against the splitting). Route narrowed: from e_small 6 at (4,9), from e_small 8 at (6,9) and larger.
- Directives: Q3 reopens for one job (40Ca NNLOsat (6,9) e_small 10, B3/B2/B1/B5, one node, at most 24 node-hours), then done; Q5 closes at 12-23T03Z, wake-up 12-25T13Z for that result.
- No budget move. CPU 1135 of 3200, GPU 15 of 15000 node-hours (nat.py).
- Both checks of this cycle confirmed (40Ca (6,9) row; 16O growing space, B3 -0.043 MeV at e3max_imsrg 9). Read first next time: whether Q3 submitted the (6,9) e10 job; Q5's final recipe.md and ANSWER.md.
