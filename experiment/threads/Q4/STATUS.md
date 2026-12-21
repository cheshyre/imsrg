Cycle 16, 2026-12-21T08:07Z: started.
Done: H1 to H5 have verdicts and frozen MP2 natural orbitals (B3, density in the full e_big space) are the basis to carry into Q3 and Q5; ANSWER.md is final and nothing is running.

Cycle 15, 2026-12-20, closed. Done criteria met: 2 of 2.
- Done: b45c read (4 of 4 converged). In calcium (EM1.8/2.0, 14 -> 8) the loss of the frozen form comes from e_dens 10 and not from the IMSRG(2) density: B3d-B2d +135 / +358 keV, B5f-B5h +100 / +338 keV (F-Q4-020). ANSWER.md checked as a whole: numbers confirmed, wording corrected, not rechecked.
- **For Q5:** B3 is recommended for EM1.8/2.0, DN2LOGO394, and NNLOsat with e_dens = e_big. For a frozen basis from an e_dens < e_big density (also the composite), first project out the holes of the density's own HF solution; offline this removes the orbital loss in calcium (tools/clean_holes.py), its effect on the energy is not tested.
- **For Q2:** 24 of your p14 runs exist in runs/Q4/b45 (`*_B4_d10_*`, `*_B5h_d10_*`, e_small 6 and 8).
- Running: nothing. Next: nothing. Needs: nothing.
- Node-hours used: cpu 127 of 500, gpu 0 of 1500.
