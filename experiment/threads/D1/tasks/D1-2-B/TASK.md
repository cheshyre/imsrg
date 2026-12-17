# Task D1-2-B: Find out from the code how the occupations for the three-body cuts (OccNat3Cut) are set, and whether a density read with NAT_density_file reaches them

Do this now: search S (below) for `occ_nat`, `OccNat3Cut`, `SetOccNat`, `GetOccNat` in `*.cc` and `*.hh`.

Thread D1, cycle 2, task 2 of 2. Time: about 25 minutes of your work. Node-hours: 0. Read only; change no code.

S = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io/src` (commit a1e4b710; read only)
D = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-2-B`
K = `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/knowledge/nat-construction.md` (read it; do not edit it)

## Steps

1. Trace where `Orbit::occ_nat` is written (every assignment, with file:line) and in which `basis` (HF, NAT, oscillator) and under which parameters each assignment runs. Include the path through `HFMBPT::ReadDensityMatrix` / `SetDensityIO` and the hybrid (`use_HF_reference_in_NAT`) path.
2. Trace where `occ_nat` is read for the three-body cuts: `OccNat3Cut` and any other cut that uses it (e.g. in `ModelSpace`, `Commutator*`, `IMSRGSolver`). Give file:line, the formula of the cut, and whether it uses the large or the `emax_imsrg` modelspace's orbits (and how occ_nat is carried over by the truncation).
3. Answer in RESULT.md, one line each: (i) with `basis=NAT NAT_density_file=...` are the cut occupations the eigenvalues of the read density? (ii) with `basis=HF` (no NAT), is occ_nat set at all, and can it be set from a density file without code changes? (iii) in the hybrid, what does occ_nat hold for the orthogonalized hole and particle orbits?
4. Propose the smallest test of charter item (d) "set the occupations used by the three-body cuts from that density": the input lines (relative to COMMON of `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-B/ref-b12.runs`, emax 8 or smaller, IMSRG3 settings as in `/pscratch/sd/h/heinzm/nat-study/main/experiment/framework/INPUTS.md` with the smallest `emax_3body_imsrg`/`e3max_imsrg`), the printed line that would show the occupations used, and the expected outcome. If (ii) needs a code change, describe it in at most 10 lines (file, function, what to add) but do not make it.

## Done when

RESULT.md answers (i), (ii), (iii) with file:line evidence and contains a proposed test.

## Write

`D/RESULT.md`, in the form of `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/framework/templates/RESULT.md`. Nothing else.

## If something is off

- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
