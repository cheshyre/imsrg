# RESULT D2-5-Z: The likely cause of the chk2 Rp2 difference is a size bug in the scratch write of Omega (ThreeBodyStorage_pn::WriteBinary writes 1/8 of the 3-body data), which only the Rp2 transform reads back. It is found by code reading and not yet tested by a run. Neither side is a clean reference until it is fixed.

Checkout read: /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/proj, HEAD dba03885. HEAD adds only the KetMap resize line over 654e7585. Nothing was edited and nothing was run.

## 1. Where projection mode projects (measured, code read)

All projection calls go through `Operator::ProjectThreeBody` (src/Operator.cc:964-969). It returns if particle_rank < 3 or `use_threebody_projection_` is false. Otherwise it calls `ThreeBodyStorage_pn::ProjectOntoKept` (src/ThreeBodyStorage_pn.cc:288-330), which zeroes every stored element whose bra or ket triple is not in the set.

Callers:
- H at the start of the flow: src/imsrg++.cc:1082.
- Eta: src/IMSRGSolver.cc:237, 247, 304, 325, 440, 484.
- Omega after `BCH_Product`: src/IMSRGSolver.cc:287, 377, 470.
- Every commutator output, so every BCH intermediate and nested commutator of the transformed Rp2: src/Commutator.cc:449 (end of `CommutatorScalarScalar`).

Not projected directly: H_saved and FlowingOps[0] (built by BCH_Transform, whose nested commutators are projected), and the `OpOut += factor*OpNested` sums in `Standard_BCH_Transform` (src/Commutator.cc:572-660). The addends are already projected and the start value has no 3-body part, so the sums stay projected.

## 2. How Rp2 is transformed (measured, code read)

- Rp2 is truncated onto `modelspace_imsrg` (src/imsrg++.cc:1639), which carries the kept list or projection set. The cut settings do reach the Rp2 chain.
- It is transformed after the flow by `imsrgsolver.Transform(op)` (src/imsrg++.cc:1672) -> `Transform_Partial` (src/IMSRGSolver.cc:908-946), one `BCH_Transform` per Omega piece.
- With IMSRG3, `Standard_BCH_Transform` allocates a pn 3-body part for Rp2 (src/Commutator.cc:597-602). So the transformed Rp2 does carry a 3-body part: compact kept-list storage in the storage cut, full storage in projection mode (projected after every commutator, Commutator.cc:449).
- H is evolved in memory by `BCH_Transform(H_saved, Omega.back())` at every step (IMSRGSolver.cc:377-383) and never re-reads Omega.
- All chk2 runs use `scratch=<run>/scr` (job_000.sh). `NewOmega` writes each finished Omega to disk (src/IMSRGSolver.cc:53-77); s-e3-dE4/out.txt lines 85 and 89 show "Omega written to file". `Transform_Partial` re-reads those pieces with `ReadBinary` (src/IMSRGSolver.cc:915-927). Only the last in-memory Omega piece is used as it is.

## 3. Most likely cause (code evidence measured; effect not tested)

`ThreeBodyStorage_pn::WriteBinary` (src/ThreeBodyStorage_pn.cc:348-353) does `f.write((char*)&MatEl[0], total_dimension)`. That writes total_dimension bytes. `pnME_type` is double (src/ThreeBodyStorage_pn.hh:11), so it should be total_dimension*sizeof(double). `ReadBinary` (lines 355-361) reads total_dimension*sizeof(pnME_type). Only the first 1/8 of the 3-body array of each scratch-written Omega survives the round trip. The rest is zeros or whatever follows in the file.

Consequences (derived):
- E0 of H is unaffected (in-memory path). Observed: energies equal in 8 of 8 pairs.
- The Rp2 transform through earlier Omega pieces uses a prefix-truncated 3-body Omega. Which triples survive depends on the layout, so the storage cut (compact array) and projection mode (full array) generally keep different sets. The storage side can be the defective one, as can the projection side. Both are defective in this sense.
- j-side Rp2 (6.341917) equals the in-commutator run (F-D2-008). Both use the full layout and the same scratch write, so they share the same truncation. This equality does not validate the j value.
- The 4 trivial pairs have ||Eta_3|| = 0 (lead's clue), so there is no 3-body Omega to lose and dRp2 = 0. This is what the bug predicts. It cannot show anything about which side is right.
- Open point: dRp2 = +0.000177 in both nontrivial pairs, with different metrics and lists. A prefix of different compact arrays (1671136 vs 2131638 elements in s, against 2261446 in j) would normally keep different sets, so identical differences are not explained by this reading. A possible explanation is that the dominant 3-body Omega weight sits in the same leading channels, so the surviving prefix is nearly the same in all layouts and the difference comes from a common small remainder. Not verified. If a fixed, list-independent difference also appears with the fix, this cause is incomplete.

Reference by the charter ("projected after each step"): the projection side is the intended reference, since its Rp2 3-body part is projected after every commutator. In this build its Rp2 still carries the truncated-Omega error, so 6.341917 is not a clean value.

Code change, in words, not made: in src/ThreeBodyStorage_pn.cc, `ThreeBodyStorage_pn::WriteBinary`, change the byte count of the MatEl write from `total_dimension` to `total_dimension*sizeof(pnME_type)` (1 line). Then re-run one pair (e3-dE4, s and j) and check whether dRp2 goes to 0. Avoiding the scratch write is not possible: imsrg++.cc:315-317 forbids scratch=/dev/null when operators are transformed.

## 4. dE2 differences of 1e-6 (derived)

They fit the same cause only qualitatively: small 3-body Omega, last printed digit. Not verified.

## Notes

- I also read src/Commutator.cc, src/ThreeBodyStorage_pn.cc, src/ModelSpace.cc, and grepped out.txt in /pscratch/sd/h/heinzm/nat-study/runs/D2/chk2 to follow the Rp2 path, beyond the three files the card lists.
- I did not check whether upstream has the same WriteBinary line.
