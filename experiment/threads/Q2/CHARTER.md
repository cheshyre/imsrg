# Charter Q2: Does the IMSRG(2) density give a better truncated basis?

**Question.** At fixed small e_small, do bases built from the IMSRG(2) density (B4 pure, B5 with HF occupied states) give energies and radii closer to the large-space reference than MP2 natural orbitals (B1, B2)? At the IMSRG(2) level this shows the failure of the MP2 orbitals; no net saving is expected, and a clean null result is a valid outcome.

**Starts when** Q1 has densities and D1 has its build (the director activates you; the driver does at hour 72 at the latest). If a product is missing when you start, say so in `STATUS.md` and prepare the run lists.

## Work

1. Take the densities from `<workdir>/products/Q1/densities/` and the binary and usage from `<workdir>/products/D1/`.
2. Validation T4 (perturbative limit) and T5 (round trip) from `experiment/PLAN.md` if D1 has not done them for your case.
3. B4 and B5 against B1 and B2 at e_small = 6, 8, 10 for 16O and 40Ca, then 48Ca: energy and radii against Q4's references (reuse Q4's B0 to B2 runs; do not repeat them).
4. Dependence on e_dens (8 against 10): is the cheaper density enough? (Shared with Q5; do the 16O part.)
5. 16O along the hardness series (EM2.0/2.0, EM2.2/2.0, NNLOsat) and 16O, 40Ca with DN2LOGO394, at e_small = 6 and 8: does the gain over MP2 orbitals grow with the hardness of the interaction?

## Done when

By hour 132: the table B1, B2, B4, B5 against the reference at e_small = 6, 8, 10 for at least 16O and 40Ca, and a verdict on the criterion "B4 or B5 cuts the error in energy and charge radius by at least 30% relative to B1" (gain, within 10% = no effect, or in between).
