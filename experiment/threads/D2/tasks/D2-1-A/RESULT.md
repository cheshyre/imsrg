Done: wrote the three-body storage and ModelSpace counting note with all six sections and file:line citations (no code run, no edits to src/).

Task D2-1-A. Done check: pass (file exists, six sections, each cites file:line; checked by reading it back structure-wise, not by script).

| What | Value | Kind | Source file |
|---|---|---|---|
| Storage used in IMSRG flow | ThreeBodyStorage_pn, one std::vector<double> MatEl | measured (read) | src/ThreeBodyStorage_pn.hh:8-16, src/Operator.cc:663 |
| Kets built from | orbits_3body_space_ (emax_3body cut), E3max cut at ket creation | measured (read) | src/ModelSpace.cc:1193, 1465 |
| Elements per channel | n(n+1)/2 diagonal, n_bra*n_ket off-diagonal | measured (read) | src/ThreeBodyStorage_pn.cc:96-100 |
| Count at imsrg++.cc:660 | counts (channel, ket) pairs passing dE3max and OccNat3Cut, out of all | measured (read) | src/ModelSpace.cc:1565-1596 |
| Proposed kept-list entry | Setup3bKets after E3max test (cc:1465); per-orbit alternative AddOrbit (cc:1193) | derived (proposal) | src/ModelSpace.cc |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/knowledge/three-body-storage.md, this file.

Not done or not verified: _iso, _no2b, _mono only skimmed via grep; the claim that the count at imsrg++.cc:660 uses `modelspace` rather than `modelspace_imsrg` was not checked against the call order; behavior of the ineffective `index == size_t(-1)` test (ThreeBodyStorage.cc:267) not investigated.

Notes: dE3max and OccNat3Cut only filter inside IMSRG(3) commutators (Commutator.cc:2326-2506); they do not reduce storage.

Next: decide whether a kept-state filter goes into Setup3bKets (storage shrinks) or stays a commutator-level filter (storage unchanged).
