# Decisions of thread Q4

- 2026-12-17 cycle 1: All Level-1 runs use EM1.8/2.0 at hw = 16 with the `emax18_e2max36` two-body file and the `ms18_36_24` 3N file (the only 3N file confirmed single precision). Reason: INPUTS.md; other interactions wait for Q1's ME_INVENTORY.md.
- cycle 1: Reference = HF-basis IMSRG(2) at emax 12 for 16O, 40Ca, 48Ca, plus emax 14 for 16O only (cpu-1x128, 8 h limit). Reason: charter item 1; emax 14 for the Ca isotopes would cost about 2 to 4 times more and is not needed for the verdicts.
- cycle 1: H5 orderings (energy, mp2) are run with B2 only (the paper's basis), e_big 14, e_small 6 and 8, for 16O and 40Ca. The default ordering (occupation) comes from the H1 set. Reason: H5 is a claim about the 2024 basis.
- cycle 1: H4 uses B2 for 48Ca on the full grid e_big {12,14,16} x e_small {6,8,10,12} (e_small <= e_big); 12->12 runs in ref12. B1 at e_big 14 x {6,8,10} is added for 48Ca so H1/H3 also have a neutron-rich case; it fills the third cpu-4x32 node at no extra node cost.
- cycle 1: e_small 12 runs with e_big 14 and 16 go on cpu-2x64 (memory of the large basis plus an emax-12 IMSRG may exceed 125 GB; not measured).
- cycle 1: Time limits are 1.5 x the measured 16O costs, raised further for Ca (assumed about 2x slower) and for the larger emax18 two-body file. Upper bound for all of cycle 1: about 54 CPU node-hours.
- cycle 1: The lead writes the run-set files (they are the plan); workers check and submit them. Charge radius is derived later from Rp2 with the standard nucleon-size corrections; the run prints Rp2, Rn2.
- cycle 1: H2 needs a print of the norm removed by Gram-Schmidt in `UseHFForHoleStates`. Asked D1 through STATUS.md; no code change by Q4 before D1 answers.
- cycle 1: Added the hw spread for H1 (16O only, EM1.8/2.0 at hw 12 and 20): HF emax 6/8/10/12 and B1/B2 eb 14 es 6/8/10 (sets hwb0, hwnat, about 19 node-hours). Reason: H1's metric includes the hw spread; these files have arrived, and their 3N file is 51,715,949,000 bytes = single precision (measured with ls -l this cycle). 16O first, as INPUTS.md requires.
- cycle 1: The rule of 48 h of queued work cannot be met with EM1.8/2.0 alone. All Level-1 EM1.8/2.0 runs are queued; the next sets (DN2LOGO394, NNLOsat) wait for Q1's ME_INVENTORY.md.
