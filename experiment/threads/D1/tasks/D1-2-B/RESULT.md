Done: with a density file the cut occupations ARE the eigenvalues of the read density (basis=NAT and basis=HF alike), but with `emax_imsrg`/`emax_3body_imsrg`/`e3max_imsrg` set the small IMSRG modelspace is rebuilt by `Init` and, by my reading of the code, loses them (occ_nat reverts to the 0/1 reference occupation), so a 5-line code change is needed before (d) can act (derived from code, not run).

Task D1-2-B. Done check: pass (i), (ii), (iii) answered with file:line and a test is proposed; nothing was run.

All lines refer to S = `/pscratch/sd/h/heinzm/nat-study/threads/D1/agents/density-io/src` (commit a1e4b710), read only. All entries are "derived from code reading", not run.

## 1. Writes of `Orbit::occ_nat`

| Where | What | Basis / parameters |
|---|---|---|
| ModelSpace.hh:54, 56 | constructor sets `occ_nat(occ)`, copy ctor copies it | every new Orbit: occ_nat = 0/1 reference occupation |
| ModelSpace.cc:1155-1170 (`AddOrbit`) | builds `Orbit(n,l,j2,tz2,occ,cvq,ind)`, so occ_nat = occ | called by every `ModelSpace::Init` (ModelSpace.cc:437, 537) |
| ModelSpace.cc:1209-1212 (`SetOccNAT`) | sets one orbit's occ_nat by label | only exposed to python (pyIMSRG.cc:100); not called by imsrg++ |
| HFMBPT.cc:187-192 (`GetNaturalOrbitals`) | `occ_nat = abs(Occ(i))` for all orbits of the large `modelspace`; Occ = eigenvalues from `DiagonalizeRho` (HFMBPT.cc:226 region), descending per (l,j2,tz2) block | called for `basis=NAT` (imsrg++.cc:637) and for `basis=HF` only if `(IMSRG3 or perturbative_triples) and OccNat3Cut>0` (imsrg++.cc:617-621) |
| HFMBPT.cc:257-262 | re-set after `UpdateReference()`, only if `use_NAT_occupations=true` | basis NAT (or HF with the condition above) |
| HFMBPT.cc:1244-1249, 1314-1319 | same two writes inside `UseHFForHoleStates` (starts 1085); `Occ` is not recomputed after the orthogonalization | hybrid, `use_HF_reference_in_NAT=true` (imsrg++.cc:638-642) |
| HFMBPT.cc:1493-1498, 1563-1568 | same two writes inside `UseHFForHoleAndValenceStates` (starts 1333) | hybrid with `use_HF_valence_in_NAT=true` |
| HFMBPT.cc:1652, 1674 | re-set after `NAT_order=energy` / `mp2` column re-sorting (`Occ` permuted at 1647, 1669) | called from `ReorderHFMBPTCoefficients` |

Density-file path: `SetDensityIO` (HFMBPT.cc:33-43) stores the file; `GetNaturalOrbitals` (HFMBPT.cc:158-161) calls `ReadDensityMatrix` (HFMBPT.cc:45-150) instead of `GetDensityMatrix`, then the same `DiagonalizeRho` and the same occ_nat write (HFMBPT.cc:187-192). `ReadDensityMatrix` puts the read gamma into `rho` in the HF basis (`NAT_density_basis=HF`), or rotates with `C` (HO: HFMBPT.cc:127; transform: HFMBPT.cc:128-148). `SetDensityIO` is called at imsrg++.cc:620 (basis HF, condition above) and imsrg++.cc:636 (basis NAT). Default `NAT_density_file=none` (Parameters.hh:116). Trace check: `Tr(rho) != A` within 1e-8 prints a warning and `exit(0)` (HFMBPT.cc:177-182 region, same test as in the MP2 path).

## 2. Reads of `occ_nat` for the three-body cuts

- Cut formula (every place): drop a 3-body ket (i,j,k) if `n_i(1-n_i) n_j(1-n_j) n_k(1-n_k) < OccNat3Cut`, with n = occ_nat. `OccNat3Cut<=0` means no cut (ModelSpace.hh:495-497; default -1, Parameters.hh:143). Also `dE3max` energy cut next to it.
- Counting: ModelSpace.cc:1583-1588 (`CountThreeBodyStatesInsideCut`), printed as "Truncations: dE3max ... OccNat3Cut ... number of 3-body states kept" at imsrg++.cc:670-673 (perturbative triples uses 679-682). This count is on the LARGE `modelspace`, before the truncation (imsrg++.cc:928-965).
- Use in the IMSRG(3) commutators: Commutator.cc:2326-2357, 2430-2507, 2581-2608 and more (381 hits of occ_nat in the file), all through `Z.modelspace->GetOccNat3Cut()` and the bra/ket orbit objects of Z's modelspace, i.e. `modelspace_imsrg`. Also Generator.cc:266-287, 475-496 and ReferenceImplementations.cc:1069-1083.
- Which modelspace: the IMSRG runs in `modelspace_imsrg` (copy of `modelspace` at imsrg++.cc:928). If any of `emax_imsrg`, `e2max_imsrg`, `e3max_imsrg`, `emax_3body_imsrg` is not -1 (imsrg++.cc:929), it calls `modelspace_imsrg.Init(eMax_imsrg, ...)` (imsrg++.cc:943). `Init` does `Orbits.resize(0)` (ModelSpace.cc:414/519) and re-adds orbits via `AddOrbit` (ModelSpace.cc:437/537) with occ_nat = occ. The following carry-over copies only `occ` (hole_map, imsrg++.cc:948-960) into `SetReference`, which calls `ClearVectors(); Init(...)` again (ModelSpace.cc:980-1004). No line copies `occ_nat` from `modelspace` to `modelspace_imsrg` (grep of all occ_nat writes in section 1: none in imsrg++.cc). Only if all four are -1 does the copy at imsrg++.cc:928 keep the large-space occ_nat.
- Consequence (derived, NOT verified by a run): in an IMSRG(3) run that sets `emax_3body_imsrg` (as the INPUTS.md recipe does), the commutators see occ_nat = 0 or 1, product n(1-n) = 0 for all orbits, and with `OccNat3Cut>0` every 3-body ket would be cut. The count line at imsrg++.cc:670-673 does not show this, because it is evaluated before the truncation. Also `imsrg3_at_end` re-sets the cut on `modelspace_imsrg` (imsrg++.cc:1161) but not the occupations.
- Output file: `<intfile>_occ_nat.dat` is written for `basis=NAT` only, from the large `modelspace` (imsrg++.cc:1815-1830). Nothing is written for basis=HF and nothing for `modelspace_imsrg`.

## 3. Answers

(i) basis=NAT, NAT_density_file given: yes for the large `modelspace`: occ_nat = abs(eigenvalue) of the read density per (l,j2,tz2) block, assigned by descending rank to the NAT orbit of that rank (HFMBPT.cc:158-161, 187-192); not carried into `modelspace_imsrg` when a truncation parameter is set (imsrg++.cc:943, ModelSpace.cc:414-437, 980-1004).
(ii) basis=HF without NAT: occ_nat is not set from the density; it stays 0/1 from the constructor (ModelSpace.hh:54) unless `IMSRG3 or perturbative_triples` and `OccNat3Cut>0`, in which case `GetNaturalOrbitals()` runs without changing the basis (imsrg++.cc:617-621) and sets it, and a `NAT_density_file` is then read by the same path without code changes (SetDensityIO at imsrg++.cc:620). Caveat: the value on HF orbit of label n is the n-th largest eigenvalue of its block (rank assignment, HFMBPT.cc:225-226 region and 187-192), not the HF orbit's own occupation. The truncation loss of section 2 applies equally.
(iii) hybrid (`use_HF_reference_in_NAT=true`): occ_nat = abs(Occ(i)) with Occ the eigenvalues of the ORIGINAL natural orbits (HFMBPT.cc:1244-1249, 1314-1319; Occ not recomputed after the zeroing, Gram-Schmidt and renormalization). So the HF hole orbit in position n of a block holds the eigenvalue of the n-th NAT orbit (close to 1 for the lowest ones), and the orthogonalized particle orbits hold the eigenvalues of their NAT parents; it is not the expectation value of the density in the new orbitals (derived, not verified by a run). The hole/particle `occ` is not touched unless `use_NAT_occupations=true`.

## 4. Proposed smallest test of item (d)

Settings: take the COMMON part of the lines of `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-1-B/ref-b12.runs` (the file has no explicit COMMON marker; I mean everything except the `basis`, `emax`, `emax_imsrg`, `use_HF_reference_in_NAT` tokens: 2bme/3bme lines, A=16 reference=O16 valence_space=O16 method=magnus Operators=...). Add the IMSRG3 line of INPUTS.md (line 86 region): `IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO eta_criterion=1e-3 ds_0=0.01`, smallest truncation from the INPUTS.md cost table: `emax=4 emax_3body_imsrg=2 e3max_imsrg=6` (row "HF emax 4": 16 cores-class, 1.3 min, 0.2 GB) plus `OccNat3Cut=1e-5 dE3max=99`.

- Run T0 (current behaviour, baseline): `basis=HF`, as above, no density file. Expect from the code: GetNaturalOrbitals runs for the cut only (imsrg++.cc:617-621); the "Truncations ... number of 3-body states kept" line counts with MP2 occupations; no printed line shows `modelspace_imsrg` occupations.
- Run T1 (item d at the density level): same plus `NAT_density_file=<path of an *_OBDM.dat or *_MP2_OBDM.dat written by an earlier run in the HF basis> NAT_density_basis=HF`. The existing printed lines are `ReadDensityMatrix: read N entries ... skipped M`, `ReadDensityMatrix: trace sum_i rho_ii (2j_i+1) = <A>` (HFMBPT.cc:126, 149) and "Truncations: ... number of 3-body states kept: X out of Y" (imsrg++.cc:673). Expected: trace = 16 within 1e-8 and X differs from T0 whenever the density differs from the MP2 one (if equal density, X equal).
- What is missing for (d): no line prints the occ_nat that the commutators use. Required code change (not made), at most 10 lines:
  1. `imsrg++.cc`, right after `modelspace_imsrg.SetReference( hole_map );` (line 960): loop over `modelspace_imsrg.all_orbits`; for each new orbit get `i_old = modelspace.GetOrbitIndex(n,l,j2,tz2)` and set `oi_new.occ_nat = modelspace.GetOrbit(i_old).occ_nat;` (3 lines; the same label map as at 948-957).
  2. Same place, print one line per orbit of `modelspace_imsrg`: `std::cout << "occ_nat_imsrg " << n << " " << l << " " << j2 << " " << tz2 << " " << occ_nat << std::endl;` and after the loop recount with `modelspace_imsrg.SetOccNat3Cut(OccNat3Cut); auto ns = modelspace_imsrg.CountThreeBodyStatesInsideCut();` printing `ns[0]` and `ns[1]` (about 5 lines).
- Expected outcome with the change: `occ_nat_imsrg` lines equal the density eigenvalues (T1) or the MP2 eigenvalues (T0) per block rank, and `ns[0]` > 0; without the change (current code) I expect `occ_nat_imsrg` = 0 or 1 and `ns[0]` = 0 for OccNat3Cut > 0 (derived from the reading in section 2; this is the claim the test would confirm or refute). A cheaper pre-test with no code change: run T0 with `OccNat3Cut=1e-5` and compare the IMSRG(3) correction to the same run with `OccNat3Cut=-1`; if the cut kills all kets the two energies agree with the IMSRG(2) energy within the IMSRG(3) correction being zero, which the existing energy lines show (not run).

Jobs submitted: none.
Files written: `/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/D1-2-B/RESULT.md`.

Not done or not verified: nothing was run, so the loss of occ_nat at `modelspace_imsrg.Init` is a code-reading result; the Commutator.cc usage was sampled (lines 2326-2608 of 381 hits), not read in full; the line HFMBPT.cc:177-182 for the trace check is by region (file read at 168-182 only partly).

Notes: the knowledge file `nat-construction.md` cites different line numbers (it describes `src/` of the lead checkout); I used S as the card says. Item (ii) caveat: occ_nat in basis HF is rank-assigned, see (ii).

Next: have the lead decide whether to write the 5-line carry-over of occ_nat after imsrg++.cc:960 (and the print) in the density-io checkout, then run T0 and T1.
