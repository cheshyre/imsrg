Cycle 2, 2026-12-17T14:07Z, started.

On track: T5 passes at 8->6 (|dE0| < 1e-9 MeV, checked) and is waiting for the 14->8 read-back runs (job 63357866, expected about 14:40Z); milestone hour 60.

Cycle 1, 2026-12-17T13:57Z. Done criteria met: 0 of 2 (T5 half done; product files not yet written).

- Done this cycle: (a)+(b) in build e8c2cef and (c)+(5) in build e0f6d48, both CHECK passed; F-D1-001 (T5 8->6, dE0 = 0) and F-D1-002 (frozen NAT keeps HF holes, max removed norm 2.6e-4), both checked; knowledge/nat-construction.md written.
- Running: t5-read R_B1_e14_s8, R_B2_e14_s8 (63357866); build a1e4b71 (63361240) with NAT_density_basis=transform (untested).
- Next: extract the 14->8 runs and extend F-D1-001, then write products/D1/BUILD and USAGE.md, then implement reading IMSRG-basis densities.
- Blocked by / needs: nothing.
- Node-hours used: cpu about 6.1 requested of 50 (actual less), gpu 0 of 100.
