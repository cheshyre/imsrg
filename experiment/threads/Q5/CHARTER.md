# Charter Q5: What is the cheapest recipe that keeps the gain?

**Question.** How large must the density space be (e_dens, and the truncations in it), is one pass enough or does iterating the density help, and what does the new production code have to implement?

**Starts when** Q2 has first results (the director activates you; the driver does at hour 120 at the latest).

## Work

1. From Q1, Q2, Q3: collect cost and gain per variant into one table (node-hours for the density against the improvement at e_small).
2. e_dens dependence: 8 against 10 (and 12 for 16O) at fixed e_small.
3. Cheaper densities: looser `eta_criterion` in the density run; density from a B2 basis truncated harder.
4. One iteration (B6): rebuild the basis from the density, recompute the density there, compare. Only if the budget allows; otherwise park it.
5. Write `knowledge/recipe.md`: the recipe step by step, each step with its evidence (finding IDs) and its cost, and the list of what the new code must implement. This file is the main deliverable of the thread.

## Done when

By hour 216: `knowledge/recipe.md` exists and `ANSWER.md` states the recommended recipe with its cost in node-hours for 16O, 40Ca, and 48Ca.
