Likely, EM1.8/2.0 only: carry B2 (2024 hybrid HF+NAT, occupation ordering) into Q3 and Q5. It converges like B1 (within 65 keV, the same 16O hw spread), keeps the HF reference energy, and lies closer to the large-space reference than B1 at e_small 8 and 10. Energy ordering is 0.4 to 4.4 MeV worse, and mp2 ordering gains nothing. Verdicts for the soft interaction: H1 supported, H3 shift removed, H5 supported. Hard interactions, H2, H4 and B3 are open. Confidence: likely (4 findings established, all soft-interaction).

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-Q4-001 | H5: energy ordering is much worse than occupation ordering (B2, 16O/40Ca, es 6/8) | +4.20 / +0.43 MeV (16O es 6/8), +4.37 / +2.71 MeV (40Ca) | yes, 2026-12-17 |
| F-Q4-002 | H3 (soft): B2 has E_ref = EHF; the B1 shift is +86/+171/+312 keV (16O/40Ca/48Ca); B2-B1 after IMSRG(2) at es 10: -21 keV (16O), -60 keV (40Ca) | see finding | yes, 2026-12-17 |
| F-Q4-003 | H5: mp2 ordering = occupation ordering at es 6; at 16O es 8 -2.2 keV, +0.0016 fm, 1.5x the wall time | 0.0 / -2.2 keV | yes, 2026-12-17 |
| F-Q4-004 | H1 (soft, e_big 14): B2 converges like B1; 16O hw spread B2 12/41/27 keV, B1 10/42/27, B0 4835/1730/529 | max |B2-B1| 65 keV, 0.004 fm | yes, 2026-12-17 |

## What is still open

- Do natural orbitals beat HF at e_small 10? At hw 16, B1/B2 es 10 lie 142-163 keV (16O) and 443-503 keV (40Ca) from HF emax 12, while HF emax 10 lies 29 and 365 keV away. h1e12 (es 12) and the emax-14 references (16O running; 40Ca/48Ca submitted) will separate a truncation deficit from the reference dependence of IMSRG(2).
- H4 (48Ca): es 10 -> 12 at e_big 14 is within the paper's criteria (-247 keV, +0.0008 fm, -0.0004 fm). e_big 16 is still running.
- Hard interactions (H1, H3, H5): every DN2LOGO394/NNLOsat run at emax >= 10 segfaults, including NN-only runs. crash11 (job 63365536) isolates the cause.
- H2: needs D1's Gram-Schmidt print. B3, B4/B5: need D1's build.

## For the new production code

- Do not offer energy ordering of natural orbitals as a default (F-Q4-001); mp2 ordering costs about 1.5x the wall time for no gain (F-Q4-003).
