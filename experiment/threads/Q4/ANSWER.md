Likely: carry B2 (2024 hybrid HF+NAT, occupation ordering, e_big 14, or 16 for neutron skins) into Q3 and Q5. For EM1.8/2.0 it converges like B1 and keeps the HF reference energy, and H4 holds for 48Ca. For NNLOsat, B1 and B2 still differ by 1.5-2 MeV at e_small <= 8, and no reference exists. Verdicts (EM1.8/2.0): H1 supported, H3 shift removed, H4 supported, H5 supported. Open: hard interactions at es 10 (crash, D1), H2 and B3 (b3h2 queued). Confidence: likely (7 findings established or partly established).

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-Q4-001 | H5: energy ordering is much worse than occupation ordering (B2, 16O/40Ca, es 6/8) | +4.20 / +0.43 MeV (16O es 6/8), +4.37 / +2.71 MeV (40Ca) | yes, 2026-12-17 |
| F-Q4-002 | H3 (soft): B2 has E_ref = EHF; the B1 shift is +86/+171/+312 keV (16O/40Ca/48Ca); B2-B1 after IMSRG(2) at es 10: -21 keV (16O), -60 keV (40Ca) | see finding | yes, 2026-12-17 |
| F-Q4-003 | H5: mp2 ordering = occupation ordering at es 6; at 16O es 8 -2.2 keV, +0.0016 fm, 1.5x the wall time | 0.0 / -2.2 keV | yes, 2026-12-17 |
| F-Q4-004 | H1 (soft, e_big 14): B2 converges like B1; 16O hw spread B2 12/41/27 keV, B1 10/42/27, B0 4835/1730/529 | max abs(B2-B1) 65 keV, 0.004 fm | yes, 2026-12-17 |
| F-Q4-005 | H4 (48Ca, soft): e_big 16, es 10 -> 12: -258 keV, +0.0008 fm R_ch, -0.0009 fm skin; e_big 14 -> 16 <= 21 keV | all within 500 keV / 0.002 / 0.0015 fm; skin e_big uncertainty ~0.001 fm | yes, 2026-12-17 |
| F-Q4-006 | IMSRG(2) basis dependence: 48Ca B2 12->12 is 330 keV above B0 e12 (same space); 16O NAT es10 is 147/167 keV above converged HF (e14), HF e10 34 keV; the 16O attribution is likely, not shown | +330 keV; +147/+167 vs +34 keV | yes, 2026-12-17 (48Ca part confirmed; 16O attribution kept as likely) |
| F-Q4-007 | Hard (16O, es 6/8): NNLOsat B2-B1 = +2073/+1506 keV, B1 shift 2643 keV; DN2LOGO394 within 80 keV, shift 277 keV | which basis is better: unknown | yes, 2026-12-17 |

## What is still open

- Hard interactions at es 10 and a converged hard reference: every IMSRG run at emax >= 10 for DN2LOGO394/NNLOsat crashed (rc 139). Since cycle 5 the crash also hits EM1.8/2.0 at es 12/emax 14 in Ca (h1e12, ref14ca). D1 owns this (director). H1/H3 for hard interactions stay inconclusive until it is fixed.
- H2 (Gram-Schmidt removed norm) and B3 (frozen NAT): run set b3h2 (build e0f6d48, jobs 63382180-63382185) is queued.
- Whether the 16O NAT-vs-HF gap at es 10 is all basis dependence: 16O B1/B2 12 -> 12 runs after the crash fix.
- B4/B5 (IMSRG density in place of MP2): waits for D1's density transform.

## For the new production code

- Do not offer energy ordering of natural orbitals as a default (F-Q4-001); mp2 ordering costs about 1.5x the wall time for no gain (F-Q4-003).
- Report the IMSRG(2) basis offset (B2 vs HF in the same space) as its own uncertainty; it is 0.1-0.3 MeV for EM1.8/2.0 (F-Q4-006).
