# Charter Q4: Which orbitals should the occupied states and the reference use?

**Question.** Pure natural orbitals (B1), the 2024 hybrid HF+NAT basis (B2), or frozen natural orbitals (B3): which gives the best truncated basis, and do the choices of the 2024 paper hold? The paper's claims H1 to H5 are listed in `experiment/PLAN.md`, section "Investigation of the 2024 hybrid basis". Each gets a verdict: supported, not supported, or inconclusive, with numbers.

## Level 1 work (MP2 densities only, existing code, starts at hour 0)

1. References: HF-basis IMSRG(2) at emax = 12 for 16O, 40Ca, 48Ca (emax = 14 for 16O if the budget allows).
2. H1: B0, B1, B2 at e_small = 6, 8, 10 with e_big = 14, for 16O and 40Ca; error in energy and radii against the reference.
3. H3: E(B2) - E(B0) against E(B1) - E(B0) at e_small = 10. Report reference energy minus HF energy for each basis.
4. H4: 48Ca, e_big = 12, 14, 16 crossed with e_small = 6, 8, 10, 12; energy, charge radius, neutron skin against the paper's 500 keV, 0.002 fm, 0.0015 fm.
5. H5: `NAT_order` = occupation, energy, mp2 at e_small = 6 and 8.
6. H2 (orthogonalization): how much norm the Gram-Schmidt step removes per orbital. This needs a small print in the code or D1's tooling; ask D1 through your `STATUS.md` before changing code yourself.

Most of these are emax = 8 or 10 runs: bundle them (see `INPUTS.md`). All of this with EM1.8/2.0 first. Repeat H1 and H3 for 16O with DN2LOGO394 and with the hardest interaction of the series (NNLOsat) once Q1's `ME_INVENTORY.md` lists them.

## Level 2 work (after D1 and Q1 products exist)

B3 (frozen natural orbitals) in the same tables, and the same comparison with the IMSRG(2) density in place of MP2 (B4 against B5).

## Done when

- H1, H3, H4, H5 have verdicts with numbers by hour 120; H2 and B3 by hour 192.
- `ANSWER.md` names the basis construction to carry into Q3 and Q5 and the evidence for it.

## Not your job

Whether the IMSRG density beats the MP2 density (Q2). H6 (valence space) is a stretch item: park it.
