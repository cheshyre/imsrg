# Design of the storage-level three-body cut (D2)

Written by the lead, cycle 1 (2026-12-17), from `three-body-storage.md` and `existing-cuts.md`. Decisions here are binding for the code cards until a later cycle changes this file and says why in `DECISIONS.md`.

## 1. What is kept

Every cut in the charter is a function of the orbit triple (p, q, r) only, not of Jpq or the total J:

| Cut | Test on the triple | Parameter |
|---|---|---|
| emax_3body | e_p, e_q, e_r <= emax_3body | existing |
| E3max | e_p + e_q + e_r <= E3max | existing |
| n(1-n) (`OccNat3Cut` metric) | prod_i n_i(1-n_i) >= eps | new: `threebody_cut=occnat` |
| thesis metric | prod_i ñ_i >= eps, with ñ = 1-n for holes, n for particles, max(n, 1-n) for valence orbits | new: `threebody_cut=thesis` |
| dE3max | sum_i abs(e_i - e_F(tz_i)) <= dE3max | new: `threebody_cut=dE` |

So the kept-state list is a **set of orbit triples** p <= q <= r. A ket |pqr; Jpq> exists if and only if its triple is kept. A matrix element <bra|O|ket> exists if and only if both triples are kept. This is exactly the projection of the charter.

## 2. Interface (one place)

- `ModelSpace` gets `std::set<std::array<int,3>> threebody_kept_triples_` and a flag `use_threebody_kept_list_` (default false).
- `ModelSpace::SetThreeBodyKeptTriples(const std::set<std::array<int,3>>&)` stores the list and calls `Setup3bKets()`.
- `ModelSpace::IsThreeBodyTripleKept(p,q,r)`: sorts the indices, returns true if the flag is off, else membership.
- `Setup3bKets` (ModelSpace.cc:1465): after the E3max test, `if (!IsThreeBodyTripleKept(p,q,r)) continue;`. Every derived structure (Ket3IndexLookup, ThreeBodyChannel ket lists, allocation in ThreeBodyStorage_pn, Truncate) follows from `Kets3`, so memory follows the list.
- Builders of the list (free functions in a new `src/ThreeBodyCut.cc/.hh`): one per metric, each returns the set from the orbits, occupations, and threshold. A fifth builder reads the list from a file (`threebody_cut_file=`, lines `p q r`), so that an external script can define the cut.
- In `imsrg++.cc`: after `modelspace_imsrg` is built (imsrg++.cc:916-930) and occupations are known, build the list and call `SetThreeBodyKeptTriples` on the model space the flow runs in. Defaults: `threebody_cut=none` → nothing is called, behavior unchanged.

## 3. Absent kets must read as zero, never throw

Known throwing paths: `ThreeBodyChannel::GetLocalIndex` (KetMap.at, ThreeBodyChannel.cc:49), `GetKetIndex_withRecoupling` (ThreeBodyStorage.cc:240-267). `IsKetInEMaxTruncations` / `IsKetValid` (ThreeBodyStorage.cc:147-205) gain the kept-list test, so every caller that already guards with them gets zero. Every N7 commutator path that looks up a 3-body element of a triple it did not take from a channel ket list must be guarded: comm231ss (sum over a), comm132ss (triples k,l,a and i,j,b), comm133ss (index replacement, already uses IsKetValid), Commutator331.cc and Commutator232.cc (prestored pair/triple bases filtered by e3max: add the kept-list test where the bases are built).

## 4. Occupations

`occ_nat` = abs(density eigenvalue), set only by `HFMBPT::GetNaturalOrbitals` (HFMBPT.cc:57). The new cut uses the signed occupation where it is available and, for now, the same `occ_nat` otherwise; the thesis metric needs hole/particle/valence labels from `Orbit::cvq` / `occ`. Negative occupations are data: with `abs`, n(1-n) of a negative n is computed from |n|. Recorded as a choice, revisited when D1 delivers occupations from a density file.

## 5. Projection reference (check 2)

A separate mode `threebody_projection=true` (default false): storage stays full; the cut inside the commutators is off (`OccNat3Cut<=0`, `dE3max` large); the three-body part of every operator returned by a commutator (`Commutator::CommutatorScalarScalar` and its 3-body outputs), of eta, and of Omega after each step is zeroed outside the kept list. Argument for equality with the storage cut: in each N7 term, every three-body input is projected and every three-body output is projected, and the internal sums over three-body intermediates only see projected inputs; so the storage cut gives the same numbers if absent elements read as exactly zero (section 3). Any difference beyond round-off is a bug in one of the two.

## 6. Checks and where they run

| Check | How |
|---|---|
| 1 no cut | new build, `threebody_cut=none` vs `baseline` build, run set ref-mn: Core Energy difference < 1e-8 MeV |
| 2 projection | storage cut vs `threebody_projection=true`, same list, same build, 16O Minnesota emax 3-4 |
| 3 unit tests | `unit_test` driver (commit c13a0ed) with a kept list applied to the model space; random operators then live only on kept kets |
| 4 empty cut | `threebody_cut_file` with an empty list vs IMSRG(2) (ref-mn `*-im2`) |
| 5 memory | printed storage size (number of 3-body MEs and bytes) vs an independent Python count from the orbit file and occupations |

## 7. Order of work

1. Interface + Setup3bKets filter + file builder + guards in IsKetValid (code card E). Check 1 and 4 possible after this.
2. Guards in the N7 commutators (card F, after E).
3. Metric builders (occnat, thesis, dE).
4. Projection mode.
5. Independent count script (card G, in parallel, no code dependency).
