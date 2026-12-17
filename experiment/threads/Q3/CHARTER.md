# Charter Q3: Does the better basis carry over to IMSRG(3)?

**Question.** Do the IMSRG(3)-N7 and perturbative-triples corrections converge faster in e_small, and in the three-body truncations, with orbitals from the IMSRG(2) density than with MP2 orbitals? This is where the benefit of the study is expected.

## Level 1 work (baseline with existing bases, starts at hour 0)

1. IMSRG(3)-N7 runs on Perlmutter with the real input: three runs finished or ran without a crash on December 17 (`experiment/prep/e8/REPORT.md`, Part E; the numbers are in `INPUTS.md`). Start from those. Input switches and their meaning: `experiment/knowledge/imsrg3-n7-recipe.md`. Never run the full IMSRG(3).
2. Cost map for 16O: wall time per flow step and peak memory against `emax_imsrg` (4, 6, 8), `emax_3body_imsrg`, and `e3max_imsrg`, in B0 and B2 bases. Write it as a table into `<workdir>/products/Q3/N7_COSTS.md`; Q5 and the director need it.
3. Perturbative triples (`perturbative_triples=true`) for B0, B1, B2 at e_small = 6, 8, 10 for 16O and 40Ca.
4. IMSRG(3)-N7 for 16O in B0, B1, B2 at e_small = 4 and 6 (8 if the cost map allows), with the three-body truncations converged as far as memory allows; record the convergence in `emax_3body_imsrg` and `e3max_imsrg`.
5. Compare each IMSRG(3) run with an IMSRG(2) run at identical solver settings (`eta_criterion`, `ds_0`).

## Level 3 work (after Q2 or Q4 name the basis, and D1's build exists)

The same tables with B4 and B5. With D2's build: the natural-orbital three-body cuts (thesis occupation metric, n(1-n) metric) in place of or on top of `emax_3body_imsrg` and `e3max_imsrg`. If D2 is not ready by hour 144, proceed with the existing truncations and say that memory was not reduced.

## Done when

- The cost map exists by hour 48.
- By hour 192: a table of the IMSRG(3)-N7 correction and the triples correction against e_small for MP2-based and IMSRG-density-based bases, and a verdict on the criterion "the corrections change less between successive e_small than with B1 or B2".

## Budget note

You hold the largest CPU budget. One IMSRG(3) production run in the thesis took days on 96 cores: measure before you scale, and keep runs inside 48 hours.
