# Charter Q1: Where do perturbative natural orbitals fail?

**Question.** How far is the MP2 one-body density from the IMSRG(2) density, and where does a truncation based on it keep the wrong subspace? Dependence on nucleus (16O, 40Ca, 48Ca), on the hardness of the interaction (the series in `experiment/framework/INPUTS.md`), and on the model spaces.

**You also make the densities every other thread needs.** This product comes first.

## Level 1 work (starts at hour 0)

1. Inventory of matrix elements, first cycle: for the five interactions in `INPUTS.md`, check that the files exist and determine the precision of each 3N file from its size (table in `INPUTS.md`). Write `<workdir>/products/Q1/ME_INVENTORY.md`: one line per interaction with paths, limits, precision, and the 16O HF energy with and without the 3N file at emax = 8. Other threads wait for this file before they use a second interaction.
2. Gate G0: the baseline build reproduces B0 and B1 for 16O at e_small = 6 twice within 1e-6 MeV (two identical runs), and the build check passes.
3. Validation at 16O, e = 6 and 8 with the real input: T1 trace (N and Z within 1e-6), T2 block structure, T3 linearity (trace with one-body operators against the directly evolved value within 1e-6). The run prints these checks.
4. IMSRG(2) densities with EM1.8/2.0 (B0 densities at e_dens = 8 on GPU slots, layout `gpu-shared-4x4`, build `gpu`; B2 densities on CPU nodes), in this order: 16O then 40Ca, B0 and B2 bases, e_dens = 8, then e_dens = 10; then 48Ca. e_dens = 12 only for 16O and one heavier nucleus, submitted early (22 to 33 hours). Then 16O at e_dens = 8 for the hardness series (EM2.0/2.0, EM2.2/2.0, NNLOsat) and 16O and 40Ca for DN2LOGO394.
5. For each density: occupation numbers per block, count and size of negative ones, compared with the MP2 occupations of the same nucleus and space (the code computes them in `HFMBPT::GetNaturalOrbitals`; thread D1 provides the MP2 density on file).

## Product

`<workdir>/products/Q1/densities/<nucleus>_<interaction>_<basis>_ebig<..>_edens<..>/` with the `_OBDM.dat` file, the input line, the trace checks, and a `README.md`. Announce each new density in your `STATUS.md`.

## Level 2 work (after D1's tooling exists)

Distance between MP2 and IMSRG densities per (l, j, tz) block and principal angles between the truncated subspaces they select at e_small = 6, 8, 10.

## Done when

- Densities at e_dens = 8 and 10 exist for 16O, 40Ca, and 48Ca in the B2 basis (milestone: 16O and 40Ca by hour 72).
- `ANSWER.md` states, with numbers, where the MP2 occupations and subspaces differ from the IMSRG(2) ones and how that scales with nucleus, space, and the hardness of the interaction.

## Not your job

Building bases from the densities (D1, Q2), IMSRG(3) (Q3).
