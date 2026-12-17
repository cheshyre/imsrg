Done: the knowledge file lists where every existing three-body cut acts in the 7 N7 commutators with file:line, and the main finding is that the active comm331ss and comm232ss (Commutator331.cc, Commutator232.cc) apply only E3max/emax_3body and have no OccNat3Cut or dE3max test, so the existing cut is not one uniform projection.

Task D2-1-B. Done check: pass (file exists with a row for each of comm330ss, comm331ss, comm231ss, comm132ss, comm232ss, comm223ss, comm133ss, each with file:line, plus rows for the two split files).

| What | Value | Kind (measured / derived / assumed) | Source file |
|---|---|---|---|
| Commutators with OccNat3Cut and dE3max tests | comm330ss, comm231ss, comm132ss, comm223ss, comm133ss | measured (read from code) | src/Commutator.cc:2332-2333, 2611-2666, 2988-3013, 7127-7157, 6238-6297 |
| Commutators with only E3max/emax_3body | comm331ss, comm232ss (active expand versions) | measured (grep 0 hits for occ_nat/dE3max) | src/Commutator331.cc, src/Commutator232.cc |
| Cut in Generator | dE3max+OccCut on bra and ket | measured | src/Generator.cc:269-270, 286-287, 478-479, 495-496 |
| Cut in IMSRGSolver | none | measured (grep) | src/IMSRGSolver.cc |
| Storage reduction by OccNat3Cut/dE3max | none, except E3max lowered via dE3max with imsrg3_at_end | measured (read) | src/imsrg++.cc:1147-1152; src/ModelSpace.cc:1559-1593 |
| Occupation source | occ_nat = abs(density eigenvalue) via GetNaturalOrbitals, else occ (0/1) | measured (read) | src/HFMBPT.cc:57; src/ModelSpace.hh:54; src/imsrg++.cc:611 |
| comm231ss final ME test uses strict ">" for OccCut, others "<" to drop | differs at cut=0 | measured (read) | src/Commutator.cc:2656-2666 vs 2613 |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/knowledge/existing-cuts.md, this file.

Not done or not verified: nothing was compiled or run; which of comm232ss_expand_reduced/_full is used depends on the runtime flag use_reduced_232_impl (not checked in a run); active-vs-commented status of function bodies was read from `/*` `*/` positions by grep, not by a compiler.

Notes: the generator comment-block reading (Generator.cc:520-626 inactive) and comm223ss_new being undispatched are from grep/reading only.

Next: decide whether the projection test needs a uniform cut added to Commutator331.cc and Commutator232.cc, or whether to restrict the study to commutators that already carry the cut.
