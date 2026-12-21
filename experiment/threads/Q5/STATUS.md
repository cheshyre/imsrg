Cycle 10, 2026-12-21T02:07Z, started.

On track, waiting for jobs: the recipe stays frozen MP2 orbitals (B3) with extra cost in e_small; where an IMSRG(2) density is wanted, it now runs in one job (truncated MP2 basis, e_dens 10, omega_norm_max 1.0, matrix from the same run) at 0.44 to 0.59 of the default wall time, readers within 6 keV (likely; NNLOsat 40Ca and one iteration B6 are running).

Cycle 9, 2026-12-21T00:07Z to about 00:50Z, closed. Done criteria met: 0 of 2 (recipe steps 3b for NNLOsat 40Ca, 4, and 7 (B6) open).
- Done: cheapb 36/36 read, F-Q5-004 extended and checked (omega_norm_max 1.0 within 0.4 keV at e_big 14). onerun read: 4 matrix gates pass, 5 of 8 readers compared (data/onerun.md). truncns complete (F-Q5-006 last row). trunch e_dens 10 gate passes; 16O: T5f 72 keV below B3 at e_small 8.
- Running: trunch 63537312 (6 readers of 40Ca at e_dens 10), b6 63568983 (pending; director's directive 3, 10.5 h).
- Next: PLAN.md "Next cycles" 1 to 4: F-Q5-008 (trunch), F-Q5-009 (onerun), F-Q5-010 (b6).
- Queue holds about 10.5 h, not 48 h, on purpose (decision 67).
- Needs: nothing from other threads. Node-hours: cpu 51 + 10.5 (b6) of 250, gpu 2.7 of 1500.
