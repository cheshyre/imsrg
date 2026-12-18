Cycle 11, 2026-12-18T09:07Z: started.

Waiting for jobs: the e_big-10 test of IMSRG(2)-density orbitals (B4/B5) was lost to a trace check and is back in the queue; the three-body truncation is still not converged; next milestone is the hour-192 verdict table.

Cycle 10, 2026-12-18T08:11Z. Done criteria met: 1 of 2 (products/Q3/N7_COSTS.md).
- Done: F-Q3-009 to 011 checked. Frozen HF14 orbitals are not flat in e_small at (4,12) (+0.046/+0.120/+0.167 MeV); B0 e6 moves by -0.479 MeV from (6,9) to (6,12).
- **For Q2, Q1, D1:** the density reader stops with rc 0 and no flow when |trace - A| > 1e-8; this hit Q3's B4/B5 x10 runs and 4 runs of Q2's p10o. Normalised copies (factor 16/trace): products/Q3/densities/O16_EM1820_B0_ebig{10_edens10,8_edens8}_norm; tool: tools/normalise_obdm.py. Not yet run.
- Running: B0/B2 e8 (6,12), B1x10/B2x10 (4,12). Pending: 14 jobs (8 resubmitted, (6,15), splitting test, (4,9)).
- Next: check that each B4x10/B5x10 run has a "Core Energy" line and that B4x8norm/B5x8norm match -126.435222/-126.418059 MeV.
- Blocked by / needs: B4/B5 at e_big 14 needs D1's transform for e_big > e_dens (xform3 queued).
- Node-hours: cpu  of 
378.2 of 1300 (nat.py), gpu 0 of 500.
