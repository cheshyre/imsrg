# Cross-thread report

At run hour 7 (2026-12-17T20:07Z) no question is answered. Q4 has a likely answer for soft interactions (carry the 2024 hybrid basis B2 forward), and Q1 has a first, unchecked sign of MP2 failure (negative MP2 occupations for harder interactions, none in the IMSRG(2) densities).

Director cycle 1. Sources: each thread's ANSWER.md, findings/, and tasks/*.RESULT.md as read this cycle, plus raw run directories where named. "Checked" means a second agent (nat-checker) confirmed the finding against raw outputs. The thread did that unless this report says the director did.

## Method in brief

- Code: imsrg++ (branch for this study), builds under `<workdir>/builds/`. Perlmutter CPU and GPU nodes. Jobs only through `tools/nat/nat.py`.
- Interactions: EM 1.8/2.0 (soft, main), EM 2.0/2.0, EM 2.2/2.0, NNLOsat, ΔNNLO_GO(394). NN files at emax 18 / e2max 36. NO2B 3N files at E3max 24, single precision (products/Q1/ME_INVENTORY.md). ħω = 16 MeV unless stated. Nuclei 16O, 40Ca, 48Ca.
- Bases (PLAN.md): B0 HF; B1 MP2 natural orbitals (NAT); B2 MP2 NAT with HF occupied states and Gram-Schmidt (2024 hybrid); B3 frozen NAT (MP2 particle block only); B4/B5 the same as B1/B2 but built from the IMSRG(2) one-body density; B6 iterated (stretch). Natural orbitals are built in a large space e_big and truncated to e_small. The IMSRG(2) density is computed at e_dens.
- Density validation: T1 trace = N, Z; T2 block structure; T3 Tr(γO) = evolved zero-body part; T4 perturbative limit; T5 file round trip. Gate G2 = T1-T5 before B4-B6 production.

## Q1: Where do perturbative natural orbitals fail?

**Current answer: open.** Confidence: open.
- Established (checked): G0 and T1-T3 pass at e6, and the GPU and CPU results agree (F-Q1-001). The 9 IMSRG(2) densities at e_dens 8 have 0 negative eigenvalues; the smallest is 4.3e-8 to 2.3e-5 (F-Q1-002). In 16O, the particle occupation per isospin rises monotonically with hardness: 0.559 / 0.639 / 0.709 / 0.837 for EM1.8 / 2.0 / 2.2 / NNLOsat (F-Q1-003, IMSRG side). Run dirs: runs/Q1/d8gpu, hard8gpu_*, hard8cpu_*.
- Not yet a finding (task result Q1-4-C, not checked): 5 of 11 MP2 densities at emax 8 have negative eigenvalues: 16O with EM2.0/2.0, EM2.2/2.0, NNLOsat, ΔNNLO_GO(394), and 40Ca with NNLOsat. The most negative is -5.9e-3 (16O NNLOsat, p1/2 proton block). EM1.8/2.0 has none. Run dir: runs/Q1/mp2e8, with the same HF energies as B0 (difference 0.0 MeV). Together with F-Q1-002, this points to a failure of MP2 that grows with hardness and is absent at IMSRG(2).
- Not usable yet: subspace angles MP2 vs IMSRG(2) (Q1-4-D: largest principal angle 3.8-19 deg at E=4, 5.6-40 deg at E=6). The two densities come from different builds, and the orbit phase is unresolved. A same-build rerun has been ordered (DIRECTIVES Q1.3).

## Q2: Does the IMSRG(2) density give a better truncated basis?

**Current answer: open, no runs.** Activated by the director at hour 7. Gate G2 is incomplete: T4 has not been run, and D1's density transform for e_big > e_dens fails (runs/D1/xform: X_B1_e8_s6, X_B2_e8_s6, X_B1_e10_s6 rc=1).

## Q3: Does the better basis carry over to IMSRG(3)?

**Current answer: open.** Confidence: open.
- Established (checked): in 16O, B0 at e4, the IMSRG(3)-N7 correction is not converged in e3max_imsrg: +0.84 / +0.51 / -0.02 / -0.12 MeV at E = 6 / 8 / 10 / 12 (F-Q3-002). So no basis comparison of the N7 correction is valid yet at E ≤ 8.
- Established: with fixed NAT orbitals, the N7 correction at (2,6) changes < 0.01 MeV per +2 in e_small for B1/B2, against 0.03-0.09 MeV for B0. This is **not** evidence for the Part A payoff, because the limits differ (F-Q3-001).
- Established: the perturbative triples printed by this build use only the last Magnus Ω piece (F-Q3-003). Without splitting they are -3.4 to -4.6 MeV in 16O and scale with ||Ω||² (artifact likely; F-Q3-004). **Triples are unusable until the code is fixed** (now assigned to D1).
- Cost: N7 time per step depends only on the three-body truncation, and a NAT basis adds only setup (products/Q3/N7_COSTS.md).

## Q4: Which orbitals should the occupied states and the reference use?

**Current answer: likely B2 for EM1.8/2.0 only.** Hard interactions, H2, H4 and B3 are open.
- H1 supported, soft (F-Q4-004, checked): B2 converges like B1, with max |B2 − B1| = 65 keV and 0.004 fm. The 16O ħω spread is 12/41/27 keV for B2 and 10/42/27 keV for B1, against 4835/1730/529 keV for B0 (e_big 14). Director spot check by nat-checker (cycle 1): **confirmed**. All 27 table cells, the 3 references and the 18 ħω-spread values were recomputed from runs/Q4/{ref12,b0small,h1nat,h4,hwb0,hwnat}/*/out.txt. Two caveats from the checker. (i) The B1-B2 gap grows with e_small (40Ca 19.5/34.7/59.7 keV at es 6/8/10), so 'like B1' is shown only up to es 10. (ii) Against the finished 16O emax-14 reference (runs/Q4/ref14/em1820_o16_B0_e14, rc 0, E = -127.201031 MeV, measured), B0 e10 is 34.2 keV away and B1/B2 es10 are 167.3/146.7 keV away (derived). So 'NAT worse than HF at es 10' in 16O is not a reference artifact.
- H3 supported, soft (F-Q4-002, checked): B2 keeps E_ref = E_HF. The B1 shift is +86/+171/+312 keV (16O/40Ca/48Ca). After IMSRG(2) at e_small 10, B2 − B1 is −21 keV (16O) and −60 keV (40Ca).
- H5 supported (F-Q4-001, F-Q4-003, checked): energy ordering is worse by 0.4-4.4 MeV. mp2 ordering equals occupation ordering within 2.2 keV and costs 1.5x the wall time.
- Open: whether NAT beats HF at e_small 10. The runs meant to decide it crashed (director read rc files): h1e12 4/4 rc 139, ref14ca 40Ca rc 134 ('stack smashing detected' after flow step 0), 48Ca rc 139. H4 for 48Ca: e_big 16 is running.

## D1: basis tooling

**(a)-(c) done, (d) open.** T5 passes exactly at 16O 8 -> 6 and 14 -> 8 (F-D1-001, checked); B3 keeps the HF holes (F-D1-002, checked). Product: products/D1/BUILD (e8c2cef).
- Open: the transform of a density from another basis fails (xform rc=1). OccNat3Cut sees 0/1 occupations in truncated spaces (F-D1-003, code reading, not run). No current Q3 run set uses OccNat3Cut, so this has no effect yet.

## D2: three-body storage cut

**Partly.** A kept-orbit-triple list in `ModelSpace::Setup3bKets` reproduces the present code exactly for no cut (15/15, F-D2-005) and for the empty list (F-D2-004). Checks 2, 3 and 5 are not passed with nontrivial lists. Check 3 is blocked because the m-scheme reference fails without any list (F-D2-003).

## Q5

Not started (driver: hour 120).

## Open risks

1. **Agent usage limit.** Q1's cycle 4 hit the limit, and no thread ran 18:07-20:07Z (state/logs/pulse.log). Agent spend was about 55 USD-equivalent in the first 7 hours (driver estimate). Compute keeps running while agents pause only if the threads keep about 48 h queued.
2. **Top risk: crash after flow step 0 at large emax_imsrg** (rc 139/134, 'stack smashing detected' = memory corruption). Seen for the hard interactions with NN+3N at emax ≥ 10, for NN-only EM1.8/2.0 at emax 10 (runs/Q4/crash10, crash11), and for **EM1.8/2.0 NN+3N** at es 12 (runs/Q4/h1e12, B1/B2) and B0 emax 14 in 40Ca/48Ca (runs/Q4/ref14ca). It is not universal: ref12 B0 e12 (3 nuclei) and ref14 16O e14 finished with rc 0. It threatens Q1's d10/d12, the Q4 references, and every e_small ≥ 12 point. It blocks the hard-interaction checks of H1/H3 at e_small 10, and possibly Q1/Q2 at e10. Owner: D1.
3. **Density transform broken** (xform rc=1). It blocks B4/B5 at e_big 14, the central comparison of Q2 and Q3. Owner: D1.
4. **Triples unusable** (F-Q3-003/004). Q3's hour-192 triples comparison depends on D1's fix.
5. **Phase consistency between builds** in Q1's MP2-vs-IMSRG(2) angles. A same-build rerun has been ordered.
6. **G2 incomplete** (T4 not run). Owner: Q2.

## Disagreements between threads

None so far. Q3 is told to use B2 as the main MP2 basis (Q4's recommendation).
