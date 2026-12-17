Likely so far, EM1.8/2.0 only: B2 (2024 hybrid) is the working choice. Its HF reference removes the B1 reference shift, and after IMSRG(2) it lies 12 to 65 keV below B1 at e_small 8 and 10. Occupation ordering beats energy ordering by 0.4 to 4.4 MeV. H1, H4 and the hard-interaction parts are still open. Confidence: likely (two findings established, no full verdict yet).

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-Q4-001 | H5: energy ordering is much worse than occupation (B2, 16O/40Ca, es 6/8) | +4.20 / +0.43 MeV (16O es6/8), +4.37 / +2.71 MeV (40Ca) | yes, 2026-12-17 |
| F-Q4-002 | H3 (soft): B2 has E_ref = EHF; B1 shift +86/+171/+312 keV (16O/40Ca/48Ca); B2-B1 after IMSRG(2) at es10: -21 keV (16O), -60 keV (40Ca) | see finding | yes, 2026-12-17 |

## What is still open

- H1: the large-space references (HF emax 12 for all nuclei, emax 14 for 16O) are still running; the error table comes from `tools/tables.py` once they are done.
- H3/H1 with hard interactions: every DN2LOGO394/NNLOsat run at emax >= 10 crashed (signal 11 after flow step 0). The crash10 diagnostic bundle (job 63362133) is pending.
- H4 (48Ca): eb16 and es12 runs still running.
- H5: the mp2 ordering runs are not finished.
- H2: needs D1's Gram-Schmidt print. B3, B4/B5: need D1's build.

## For the new production code

- Do not offer energy ordering of natural orbitals as a default (F-Q4-001).
