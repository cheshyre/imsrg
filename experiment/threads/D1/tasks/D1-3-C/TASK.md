# Task D1-3-C: Work out the correct perturbative-triples formula for a split Magnus Omega and write a fix plan (code read only)

Do this now: open `/pscratch/sd/h/heinzm/nat-study/main/experiment/threads/Q3/findings/F-Q3-003.md`, then `F-Q3-004.md` in the same directory.

Thread D1, cycle 3, task 3 of 3. Time: about 30 minutes of your work. Node-hours: 0 (read only; no code edits, no jobs).

S = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io/src` (read only for you)
L = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`
Background (director): `IMSRGSolver::GetPerturbativeTriples` uses only `Omega.back()`; per-piece accumulation is commented out. F-Q3-004: no-split values (-3.4 to -4.6 MeV) still scale with ||Omega||^2, so the formula itself may be wrong, not only the accumulation.

## Steps

1. Read `S/IMSRGSolver.cc` GetPerturbativeTriples in full (and the commented-out accumulation, `pert_triples_sum`, NewOmega, the BCH transform used for Htilde, SetBCHSkipiEq1). Write down, with file:line, exactly which operators enter: which Omega, which H (bare, transformed, with/without first-order term), which commutator (comm223ss), which energy denominators.
2. Find the formula it is meant to implement. Look for comments, `git -C S/.. log -S GetPerturbativeTriples --oneline`, and any reference in the source; the standard form is the [T]-like correction E3 = sum |W_abc,ijk|^2 / (e_ijk - e_abc) with W = [Omega_2, H~]_3 or [eta, H]_3 at the end of the flow. State whether, for a single unsplit Omega, the code computes that form, and whether ||Omega||^2 scaling is expected for it (it is expected if W is linear in Omega).
3. For a split Omega (exp(Om_n)...exp(Om_1)): state what the correct W is (e.g. the 3-body part of [Omega_total, H] needs the full Omega via BCH, not the sum over pieces) and propose the smallest code change that gives it, e.g. (a) force a single Omega piece for triples runs (omega_norm_max large) and say what that costs, or (b) accumulate Omega pieces by BCH into one Omega before comm223ss. Give file:line for the change and pseudo-code.
4. Propose one validation case using a run Q3 already has (`/pscratch/sd/h/heinzm/nat-study/runs/Q3/`, q3-tri-*): the input line change and the expected outcome (e.g. split vs forced-single must agree within X).

## Done when

RESULT.md answers, with file:line evidence: what the code computes now; whether ||Omega||^2 scaling is a bug or expected; the proposed change; one validation run.

## Write

`L/experiment/threads/D1/tasks/D1-3-C/RESULT.md` (form of `L/experiment/framework/templates/RESULT.md`). Nothing else.

## If something is off

- The function differs from what F-Q3-003 describes: say so in RESULT.md with the lines, and continue with what the code does.
- Anything unexpected: write one line under "Notes" in RESULT.md and continue; do not edit code.
