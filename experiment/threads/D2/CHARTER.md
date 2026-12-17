# Charter D2: Three-body cut that saves memory (development)

**Goal.** Every three-body truncation is applied at the storage level, through one interface that takes the list of kept three-body states, so that memory follows the number of kept states: `emax_3body_imsrg` and `e3max_imsrg` (already at storage level), the thesis occupation metric, the n(1-n) metric (`OccNat3Cut`), and if possible `dE3max`. Definitions and background: `experiment/PLAN.md`, sections "Background" (three-body truncation table) and "Threads and their order" (checks for D2).

The production recipe is IMSRG(3)-N7 (`experiment/knowledge/imsrg3-n7-recipe.md`): the cut must work for the commutators N7 uses (`comm330ss`, `comm331ss`, `comm231ss`, `comm132ss`, `comm232ss`, `comm223ss`, `comm133ss`). The other three-body commutators come second.

## Work

1. Read the three-body storage (`src/ThreeBodyStorage*.hh/.cc`, `src/ThreeBodyME.*`), the cut code in the commutators (`OccNat3Cut`, `dE3max`, `IsKetValid`), and the counting routine in `src/ModelSpace.cc`. Write `knowledge/three-body-storage.md`: how states are enumerated and stored, where each existing cut acts. This is a deliverable.
2. Design the kept-state list and write it down before coding (`knowledge/cut-design.md`).
3. Implement behind a new parameter; default is the present behavior.
4. The five checks. A cut is defined as a projection: a three-body operator keeps only elements whose bra and ket both pass.
   1. No cut: results equal the present storage within 1e-8 MeV.
   2. Projection reference: equal to a run on the full storage in which every three-body operator is projected after each step, with the cuts inside the commutators off.
   3. The commutator unit tests against the m-scheme reference (`src/UnitTest.hh`) pass with projected random operators.
   4. A cut that removes every state reproduces IMSRG(2).
   5. Measured storage follows a count of kept states made by a separate script.
5. The existing cut inside the commutators is compared as a diagnostic only. A difference from the projection reference is a finding about that code, not a failure of yours.

## Product

`<workdir>/products/D2/BUILD`, `USAGE.md`, and the five check outputs.

## Done when

The five checks pass for the N7 commutators. Milestone: hour 144. If that is out of reach, deliver by hour 144 what is proven (which checks pass, for which cuts) so that Q3 can decide.

## Rules for code

As D1: small commits, defaults unchanged, build check before use, one code-editing agent per checkout (`nat.py worktree add --thread D2 --task <name>`). Tests run as jobs at small sizes (16O, emax 2 to 4, Minnesota potential is allowed for unit checks: `2bme=Minnesota fmt2=schematic hw=20`).
