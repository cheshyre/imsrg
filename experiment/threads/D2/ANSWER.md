Open: a single kept-orbit-triple list filtered in `ModelSpace::Setup3bKets` is the designed interface and its first code is committed (0792f8b, guards for the N7 commutators in progress), but nothing is built or tested yet and none of the five checks has run. Confidence: open.

## Evidence

| Finding | Claim | Key number | Checked by a second agent |
|---|---|---|---|
| F-D2-001 | Active comm331ss/comm232ss apply no OccNat3Cut/dE3max test; this differs from a projection only if the input H3 has elements outside the kept set | code reading, Commutator331.cc / Commutator232.cc | yes (restated after checker) |
| F-D2-002 | comm231ss tests bra orbitals where ket orbitals c,d are meant | Commutator.cc:2631-2633 | yes |

Deliverables written: `knowledge/three-body-storage.md`, `knowledge/existing-cuts.md` (charter work item 1), `knowledge/cut-design.md` (item 2).

## What is still open

- Checks 1-5: need builds 0792f8b / guard build, the ref-mn references (job 63357381), the unit-test baseline (job 63358281).
- Metric builders (occnat, thesis, dE) and the projection-reference mode are not written.
- `tools/count3b.py` does not model all Pauli exclusions of `CheckChannel_ket`; it must match the code's no-cut count before check 5 can use it.

## For the new production code

- All charter cuts are functions of the orbit triple, so one list of kept triples suffices (cut-design.md section 1).
