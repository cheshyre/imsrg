Likely: with MP2 densities, carry frozen natural orbitals (B3, occupation ordering, e_big 14, or 16 for neutron skins, density in the full e_big space) into Q3 and Q5; the 2024 hybrid (B2) is equivalent for EM1.8/2.0 (within 29 keV at e_small 6 to 12 and e_big 14, 31 keV at e_big 16), so finished B2 runs need no repeat, while for hard interactions at e_small 6 and 8 B3 lies 0.02 to 5.3 MeV below B2 and agrees with it within 27 keV at e_small 12.

| Claim of the 2024 paper | EM1.8/2.0 | DN2LOGO394, NNLOsat | Findings |
|---|---|---|---|
| H1: the hybrid keeps the convergence of the natural orbitals | supported (16O, 40Ca, 48Ca) | supported for energies, each basis against its own value at e_small 12 (16O, 40Ca). For NNLOsat the radius of B2 converges more slowly at e_small 6 (factor 2 to 3), alike from e_small 8. B1 and B2 go to different energies; 40Ca NNLOsat still moves by 1.5 MeV from 10 to 12 | F-Q4-004, 016 |
| H2: the orthogonalization changes little | supported by the removed norm (at most 4.1e-4, MP2 densities; Loewdin not tested) | small for DN2LOGO394 (1.3e-3 in 16O, 1.5e-3 in 40Ca); not supported for NNLOsat (2.9e-2 and 3.9e-2) | F-Q4-009; 40Ca: data/level1.csv |
| H3: the HF reference avoids the shift of the natural-orbital reference | supported; after IMSRG(2) B2 is closer to HF than B1 by 21 to 65 keV | the shift of the reference energy is removed by construction (2.6 and 7.0 MeV for NNLOsat). After IMSRG(2) B2 is closer to HF than B1 for DN2LOGO394; for NNLOsat it still deviates by +0.55 (16O) and +1.28 MeV (40Ca) at e_small 12, likely mostly an effect of the splitting of Omega: without splitting B2 agrees with HF within 11 keV at emax 10, B1 does not (-1.6 and -5.9 MeV) | F-Q4-002, 016, 021 |
| H4: e_big 16 and e_small 10 are converged for 48Ca | supported, with B2 and with B3; E3max not varied; about 0.001 fm left in the skin from e_big | 48Ca not tested; e_small 10 does not meet 500 keV for 40Ca NNLOsat (1.4 to 1.5 MeV from 10 to 12) | F-Q4-005, 017 |
| H5: ordering by occupation | supported against energy ordering (16O, 40Ca); mp2 ordering equivalent | supported against energy ordering (16O); mp2 ordering inconclusive (16O both, 40Ca NNLOsat); signed occupation does not repair B2 and has no consistent effect in B1 (16O) | F-Q4-001, 003, 011, 015, 019 |

H3 in the charter's form, with the default splitting of Omega (these values contain truncation and the equal-space offset; at emax 10 the splitting-dependent offset of B2 is 139, 327, and 323 keV for 16O, 40Ca, and 48Ca with EM1.8/2.0, and 530 and 1079 keV for 16O and 40Ca with NNLOsat; F-Q4-021): E - E(HF, emax 14) at e_small 10, e_big 14, B1 / B2 in keV (data/cycle14.md): EM1.8/2.0 16O +167 / +147, 40Ca +547 / +488, 48Ca +691 / +625; DN2LOGO394 16O +402 / +331, 40Ca +1198 / +1038; NNLOsat 16O -891 / +586, 40Ca -2779 / +2793.

What limits the answer: the basis dependence in one and the same space, which has two parts (F-Q4-016, 021).
- HF against B2 and B3, which share the reference: with the default splitting of Omega (omega_norm_max 0.25, used in all runs of Q4) HF lies 0.54 and 1.12 MeV below B2 for NNLOsat (16O and 40Ca, 12 -> 12). At emax 10, runs of Q2 without splitting reduce this offset from 0.53 and 1.08 MeV to at most 11 keV, and for EM1.8/2.0 from 139 to 327 keV to at most 4 keV. So it is mostly an effect of the splitting and says nothing about the quality of the orbitals. At emax 12 for NNLOsat this is an extrapolation.
- B1 against B2, with different references: B1 lies 1.4 MeV (16O) and 5.4 MeV (40Ca) below B2 for NNLOsat (12 -> 12), and the gap grows without splitting (emax 10: 1.34 to 1.64 and 4.94 to 5.92 MeV). Normal ordering of the 3N force and the IMSRG(2) truncation are not separated here; Q3 tests this at emax 4: F-Q3-022 (likely, not checked by a second agent; read 2026-12-22) points to the normal ordering of the 3N force (16O NNLOsat, B1 - B2 grows from -58 to -136 keV from IMSRG(2) to N7 with the 3N force, shrinks from -189 to -23 keV with NN only). Not used for any verdict here.

No IMSRG(2) run can say which of B1 and B2 is closer to the exact energy. B3 is preferred over B1 because it keeps the HF reference, not because B1 is shown to be wrong. The choice of B3 does not depend on the splitting where tested: without it, B3 still has the smaller truncation error than B2 for NNLOsat at e_big 10 (e_small 6 / 8: 16O 2.97 / 0.22 against 4.26 / 0.31 MeV, 40Ca 49.7 / 7.7 against 55.3 / 9.0 MeV).

B3 against B2 by the truncation error inside each basis (distance from its own e_small 12 value, e_big 14, MP2 densities, F-Q4-017):

| Case | e_small 6, B2 / B3 [MeV] | e_small 8, B2 / B3 [MeV] |
|---|---|---|
| 16O NNLOsat | 5.25 / 3.26 | 0.45 / 0.31 |
| 16O DN2LOGO394 | 0.83 / 0.74 | 0.112 / 0.083 |
| 40Ca NNLOsat | 58.86 / 53.54 | 13.04 / 11.38 |
| 40Ca DN2LOGO394 | 16.28 / 16.17 | 2.53 / 2.12 |
| 40Ca EM1.8/2.0 | 9.88 / 9.88 | 1.41 / 1.38 |
| 48Ca EM1.8/2.0 | 15.23 / 15.26 | 2.50 / 2.52 |

16O EM1.8/2.0 is missing because B2 was not run at e_small 12. B3 is recommended for the three interactions, in the cases tested here (48Ca with EM1.8/2.0 only): a clear energy gain for NNLOsat and for 40Ca DN2LOGO394 at e_small 8, a small one otherwise for DN2LOGO394, none for EM1.8/2.0 in calcium. In the radius of 16O NNLOsat at e_small 8, B3 is farther from its limit than B2 (0.0023 against 0.0013 fm).

Condition: these results hold for a density in the full e_big space. With a density from e_dens 10 at e_big 14 the frozen form lies 100 to 358 keV above the hybrid one in calcium (EM1.8/2.0, e_small 8), for MP2 and IMSRG(2) densities alike; there use the hybrid form. This is not general: for 40Ca NNLOsat the frozen form stays 0.46 and 4.0 MeV lower at e_small 8 and 6 with the MP2 density (F-Q4-020).

IMSRG(2) densities, pure against hybrid (B5h - B4, e_dens 10, e_big 14, e_small 6 / 8): EM1.8/2.0 16O +19 / -15, 40Ca -62 / -127, 48Ca -205 / -264 keV; 16O DN2LOGO394 +25 / -76 keV; NNLOsat 16O +2.02 / +1.47, 40Ca +6.49 / +6.41 MeV. The picture is the one of the MP2 densities: close for the softer interactions, a gap of 1.5 to 6.5 MeV for NNLOsat. At equal density space the IMSRG(2) density lowers the calcium energies (EM1.8/2.0, e_small 8, hybrid and frozen) by 69 to 129 keV; a similar change of 55 to 78 keV is seen at 8 -> 8. Q2 decides on the density.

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
| F-Q4-016 | Hard: the B2-B1 gap for NNLOsat is there without truncation; B1 and B2 converge alike in e_small | B2-B1 at 12 -> 12 +1.44 MeV (16O), +5.40 MeV (40Ca) | numbers yes, 2026-12-20; wording corrected after the check, not rechecked |
| F-Q4-017 | B3 equals B2 without truncation and lies below it at e_small 8 in all seven cases | 12 -> 12 at most 26 keV; es 8 -10 keV to -1.65 MeV | numbers yes, 2026-12-20; wording corrected after the check, not rechecked |
| F-Q4-018 | B4/B5 at e_big 14, e_dens 10, against MP2 densities at e 14 | 16O -138 to -12 keV (EM1.8/2.0, DN2LOGO394); calcium -57 to +340 keV (EM1.8/2.0) | numbers yes, 2026-12-20; wording corrected after the check, not rechecked |
| F-Q4-019 | H5, 40Ca NNLOsat: mp2 ordering without a consistent advantage | -226 / +111 keV (es 6/8) | numbers yes, 2026-12-20; wording corrected after the check, not rechecked |
| F-Q4-020 | EM1.8/2.0, e_small 8, calcium: frozen orbitals from a density with e_dens 10 at e_big 14 lie above the hybrid ones, for both density types | B3d-B2d +135 / +358 keV, B5f-B5h +100 / +338 keV (40Ca / 48Ca) | numbers yes, 2026-12-20; wording corrected after the check, not rechecked |
| F-Q4-021 | The equal-space offset of B2 and B3 from HF depends on the splitting of Omega and nearly vanishes without it (B3: NNLOsat only); that of B1 falls by 78 to 87% for EM1.8/2.0 and grows for NNLOsat | emax 10, B2: +139 to +1079 keV (split), at most 11 keV (unsplit); B1 unsplit +21 to +86 keV (EM1.8/2.0), -1.64 / -5.91 MeV (NNLOsat) | numbers yes, 2026-12-21; wording corrected after the check, not rechecked |

## What is still open

- Which of B1 and B2/B3 is closer to the exact NNLOsat energy. It needs a method beyond IMSRG(2) (PARKED.md).
- The explanation in F-Q4-020 (hole occupation left in the particle block) is tested on the orbitals only, not by an IMSRG(2) run.
- Not run: 16O EM1.8/2.0 B2 at 14 -> 12, DN2LOGO394 B3 at 12 -> 12, 40Ca DN2LOGO394 at 12 -> 12, Loewdin orthogonalization.
- Not repeated with the stack setting: B1 at es 10, 48Ca B2 at es 12, and some HF runs. Nothing points to an error there.
- The runs of Q4 were not repeated without splitting of Omega; the unsplit runs are Q2's at e_big 10 and 12. Missing there: HF for DN2LOGO394, B3 for EM1.8/2.0, NNLOsat above emax 10.
- Not run, scope limits: B4/B5 at e_small 10 and for 40Ca DN2LOGO394; MP2 controls at e_dens 10 for EM1.8/2.0 at e_small 6 and in 16O, and for DN2LOGO394; frequencies other than hw 16 for 40Ca and 48Ca; 48Ca with a hard interaction; other E3max; ordering tests in 48Ca, energy and signed ordering for hard interactions in 40Ca, mp2 ordering for 40Ca DN2LOGO394.
- H6 (valence space) is parked, as the charter asks.

## For the new production code

- Make frozen natural orbitals (B3) the default and keep B2 as an option: B3 keeps the HF reference energy, needs no orthogonalization, and loses less to truncation for hard interactions (F-Q4-017).
- Warn when a density is read from a smaller space (e_dens < e_big). For the frozen form, project the holes of the density's own HF solution out first: this removes the orbital loss in calcium offline, its effect on the energy is untested (F-Q4-020).
- Do not offer energy ordering of natural orbitals as a default (F-Q4-001); mp2 ordering costs about 1.5x the wall time for no gain with EM1.8/2.0 (F-Q4-003) and no consistent gain for the hard interactions (F-Q4-011, 019).
- Make the treatment of negative occupations an explicit choice, and print signed occupations (F-Q4-009).
- Compare bases only at the same omega_norm_max, and print it with every energy. The offset of B2 and B3 from HF in the same space (at emax 8 with EM1.8/2.0: +0.13 MeV in 16O, +0.31 in 40Ca, +0.30 in 48Ca; 1.0 to 1.1 MeV for 40Ca NNLOsat at emax 8 and 12) is likely a sensitivity to the splitting of Omega and not a property of the orbitals: where tested (emax 10, and emax 12 for 40Ca EM1.8/2.0), it falls to at most 11 keV without splitting; emax 8 and NNLOsat at emax 12 are extrapolations. Quote the sensitivity to omega_norm_max as an uncertainty of its own: the energies move by 0.04 to 2.1 MeV when the splitting is removed (emax 10 and 12), and which setting is more accurate is not known (F-Q4-006, 013, 021, data/same_space.md).
