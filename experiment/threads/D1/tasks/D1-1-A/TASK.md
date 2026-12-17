# Task D1-1-A: Write how the natural-orbital basis is built into a knowledge file

Do this now: open `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/src/HFMBPT.cc` (functions GetNaturalOrbitals, GetDensityMatrix, DiagonalizeRho, UseHFForHoleStates, ReorderHFMBPTBasis or similar).

Thread D1, cycle 1, task 1 of 3 in this cycle. Time: about 30 minutes of your work. Node-hours: 0.

## Steps

1. Read `src/HFMBPT.cc`, `src/HFMBPT.hh` in `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead`: how rho (MP2 density) is computed, in which basis, with which m-substate convention; how DiagonalizeRho orders and phases natural orbitals; what `UseNATOccupations`, `OrderNATBy` (occupation, energy, mp2), `UseHFForHoleStates`, `UseHFForHoleAndValenceStates` do (the hybrid orthogonalization: which vectors are projected out, where a "removed norm" per orbital could be printed); where C, C_HF2NAT, C_HO2NAT are set.
2. Read `src/imsrg++.cc` lines 100-160, 580-660, 790-830, 1400-1430, 1795-1830: how `basis=NAT`, `use_HF_reference_in_NAT`, `NAT_order`, `OccNat3Cut` (line 611) and the truncation to `emax_imsrg` work (which orbits are kept, how the small modelspace's orbit index/n maps to the large-space NAT orbits), and what is saved in `<intfile>C.mat` and `_occ_nat.dat`.
3. Read `WriteOneBodyDensityMatrix` in `src/imsrg_util.cc` (~line 872) and the `compute_obdm` block of imsrg++.cc: the file format, the basis of the IMSRG density, the m-substate convention; state whether it equals the HFMBPT rho convention (hole = 1 per m-state).
4. Write `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/knowledge/nat-construction.md`: sections "MP2 density", "Diagonalization and ordering", "Hybrid (HF occupied)", "Truncation to emax_imsrg and orbit labels", "Occupations for 3-body cuts (OccNat3Cut, occ_nat)", "Carrying a density back to the HO basis" (formula with the stored matrices, and which file stores them), "Hook points for new code" (file:line). Cite file:line for every statement.

## Done when

`/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/knowledge/nat-construction.md` exists, has all seven sections, and each section cites at least one file:line.

## Write

`/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-A/RESULT.md` (form of `experiment/framework/templates/RESULT.md`) and the knowledge file. Nothing else; do not edit code.

## If something is off

- A statement you cannot pin to code: mark it "not verified" in the file.
- Anything unexpected: write one line under "Notes" in RESULT.md and stop. Do not investigate it.
