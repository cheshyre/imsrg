Likely: carry B2 (2024 hybrid HF+NAT, occupation ordering, e_big 14, or 16 for neutron skins) into Q3 and Q5 for EM1.8/2.0, where frozen natural orbitals (B3) differ by at most 28 keV and 0.001 fm at e_small 6, 8, and 10; for hard interactions the choice is open, with B3 as the candidate: for 16O NNLOsat B3 is 2 MeV below B2 at e_small 6 and 21 keV above it at e_small 10, while B1 stays 1.5 MeV below both.

Verdicts for EM1.8/2.0: H1 supported, H2 supported (Gram-Schmidt removes at most 4.1e-4 of the norm, and B2 and B3 agree within 28 keV; Loewdin not tested), H3 supported (B2 removes the shift of the reference energy), H4 supported (48Ca), H5 supported. For the hard interactions (16O): H2 is not supported for NNLOsat; H5 is supported against energy ordering (0.35 to 14.5 MeV worse), mp2 ordering is inconclusive, and signed occupation ordering is worse at e_small 8 (F-Q4-015); H1 and H3 hold for DN2LOGO394 within 71 keV at e_small 10 and are open for NNLOsat: B1 and B2 move by similar amounts from e_small 8 to 10 (388 and 418 keV) but stay 1.48 MeV apart (F-Q4-014), and they differ by 1.05 MeV (16O) and 3.9 MeV (40Ca) at 8 -> 8 without truncation (F-Q4-013). Missing there: e_small 12, the 12 -> 12 comparison, and a converged NNLOsat reference (all queued).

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
| F-Q4-008 | B3 against B2 at e_big 14: at most 28.4 keV and 0.001 fm apart for EM1.8/2.0 (es 8 slightly lower, es 6 no consistent sign), lower for hard interactions in 16O | B3-B2 at es 8: -28/-23/-10 keV (16O/40Ca/48Ca), -22 keV (DN2LOGO394), -119 keV (NNLOsat); NNLOsat es 6: -1965 keV | numbers yes, twice, 2026-12-18; wording corrected after the second check, not rechecked |
| F-Q4-009 | H2: Gram-Schmidt removes little norm except for NNLOsat; the code ranks orbitals by abs(occupation) and so keeps some with negative occupation | max removed norm 2.5e-4 to 4.1e-4 (soft), 1.3e-3 (DN2LOGO394), 2.9e-2 (NNLOsat) | yes, 2026-12-18 |
| F-Q4-010 | Crash at large spaces: likely a 2 MB thread stack; D1 confirmed it on two NN-only inputs (F-D1-005), OMP_STACKSIZE=1G avoids it | default thread stack 2 MB with an unlimited stack limit, 8 MB with an 8 MB limit | F-D1-005 yes, F-Q4-010 no |
| F-Q4-011 | H5 for hard interactions (16O, es 6/8): energy ordering much worse; mp2 ordering without a consistent advantage | energy +0.35 to +14.5 MeV; mp2 0/-11 keV (DN2LOGO394), -527/+228 keV (NNLOsat) | numbers yes, 2026-12-18; wording corrected after the check, not rechecked |
| F-Q4-012 | 16O, hard: the B1/B2/B3 differences hardly depend on the frequency (NNLOsat hw 12 to 16, below 90 keV; DN2LOGO394 hw 12 to 20, same signs), so frequency does not separate the bases at es 8 | NNLOsat B2-B1 +1987 to +2073 keV (es 6), +1423 to +1506 keV (es 8); DN2LOGO394 +61 to +88 keV (es 6), -61 to -64 keV (es 8), all bases within 90 keV | numbers yes, 2026-12-18; wording corrected after the checks, not rechecked |
| F-Q4-013 | Equal spaces (8 -> 8), no truncation: B2 and B3 agree closely; B1 differs from them, by MeV for NNLOsat; all natural bases lie above HF except B1 for NNLOsat | B3-B2 at most 1 keV (EM1.8/2.0, EM2.0/2.0, DN2LOGO394), 4 (EM2.2/2.0), 18 / 30 keV (NNLOsat 16O / 40Ca); B2-B1 -206 to -20 keV (softer), +1.05 / +3.88 MeV (NNLOsat); B2-B0 +134 to +976 keV | numbers yes, 2026-12-18; wording corrected after the check, not rechecked |
| F-Q4-014 | es 10, e_big 14: the B2-B1 gap of 16O NNLOsat does not close; B2 and B3 are close; the runs with the stack setting repeat the old digits | B2-B1 +1477 keV (NNLOsat), -71 (DN2LOGO394); B3-B2 +21 / -0.3 keV (hard), -0.5 / -26 / -25 keV (16O/40Ca/48Ca soft) | numbers yes, 2026-12-19; wording corrected after the check, not rechecked |
| F-Q4-015 | Signed instead of absolute occupation ordering does not repair B2 for NNLOsat | B2 +0.68 / +2.92 MeV, B1 -0.96 / +0.93 MeV (es 6/8); soft at most 11 keV | numbers yes, 2026-12-19; wording corrected after the check, not rechecked |

## What is still open

- The finished runs at es >= 10 without the stack setting: 16O, 40Ca, and 48Ca B2 at e_big 14, es 10 are reproduced digit for digit (F-Q4-014), and so are the B0 runs listed in F-D1-008. B1 at es 10, all es 12 runs, the other frequencies, 16O B0 e14, and 48Ca B0 e12 have no repeat; nothing points to an error there, but what rests on them stays provisional.
- A converged reference for NNLOsat: emax 12 and 14 are queued (same12, ref14h); 16O HF emax 10 exists (runs/Q1/hard10gpu, -123.788 MeV) but is 2.8 MeV below emax 8. At es 8, B1 is 1.2 MeV below it, B2 and B3 are 0.3 and 0.2 MeV above it.
- Why B1 and B2/B3 differ by 1.5 MeV for NNLOsat at es 8 and 10: about two thirds (1.05 MeV) has a counterpart at 8 -> 8 without truncation (F-Q4-013). Not separated: reference state, normal ordering of the 3N force, orbitals. Whether it persists at 12 -> 12: same12h, queued.
- For the hard interactions, the hw spread at es 10 and in the HF basis (hwhard10, hwhardr): queued.
- The second nucleus and larger spaces for the hard interactions: 40Ca (ca40h, ca40hr, ca40hr14), es 12 (hard12), e_big 16 (eb16h), all queued.
- 16O and 40Ca B1/B2/B3 12 -> 12 for the NAT-HF gap (F-Q4-006): queued (same12).
- B4/B5 (IMSRG(2) density in place of MP2) at e_big 14, pure, hybrid, and frozen, with MP2 controls for NNLOsat: queued (b45). Q2 runs e_big = e_dens.

## For the new production code

- Offer frozen natural orbitals (B3) next to B2: they keep the HF reference energy and need no orthogonalization (F-Q4-008).
- Do not offer energy ordering of natural orbitals as a default (F-Q4-001); mp2 ordering costs about 1.5x the wall time for no gain (F-Q4-003).
- Make the treatment of negative occupations an explicit choice, and print signed occupations (F-Q4-009).
- Report the IMSRG(2) basis offset (natural orbitals vs HF in the same space) as its own uncertainty: for B2 +0.13 MeV (16O), +0.31 (40Ca), +0.30 (48Ca) at emax 8 with EM1.8/2.0, 0.33 MeV in 48Ca at emax 12, and up to 1 MeV for 40Ca NNLOsat (F-Q4-006, F-Q4-013).
