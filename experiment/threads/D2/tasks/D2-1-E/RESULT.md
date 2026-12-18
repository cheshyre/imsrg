# Result D2-1-E

The kept-triple interface (default off), the file-driven cut threebody_cut=file, and the storage print are committed as 0792f8b in /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/kept, and the build job 63357920 is submitted (PENDING at submit time); nothing was compiled or run, so none of it is tested yet.

## Numbers and facts
- Commit: `0792f8b9` "D2: kept-triple interface, threebody_cut=file, storage print; default unchanged" (measured, git log).
- Diff touches only src/ModelSpace.cc, ModelSpace.hh, Parameters.hh, ThreeBodyStorage.cc, imsrg++.cc: 87 insertions, 3 deletions (measured, git diff --stat). No getter needed: `ThreeBodyME::Dimension()` already exists.
- Build job 63357920 (nat-D2-build-0792f8b, 0.125 node-h); build dir /pscratch/sd/h/heinzm/nat-study/builds/0792f8b; usable when its CHECK file shows reference values (measured, nat.py output / nat.py jobs).
- Done-when check: git log and diff stat as above, build job listed by `nat.py jobs --thread D2`.

## Changes (file:line, grep of the committed tree)
```
src/ModelSpace.cc:73:   dE3max(ms.dE3max), threebody_kept_triples_(ms.threebody_kept_triples_), use_threebody_
src/ModelSpace.cc:111:   dE3max(ms.dE3max), threebody_kept_triples_(std::move(ms.threebody_kept_triples_)), us
src/ModelSpace.cc:1057:  use_threebody_kept_list_ = ms.use_threebody_kept_list_;
src/ModelSpace.cc:1113:  use_threebody_kept_list_ = ms.use_threebody_kept_list_;
src/ModelSpace.cc:1433:void ModelSpace::SetThreeBodyKeptTriples(const std::set<std::array<int,3>>& triples)
src/ModelSpace.cc:1441:  use_threebody_kept_list_ = true;
src/ModelSpace.cc:1445:void ModelSpace::ClearThreeBodyKeptTriples()
src/ModelSpace.cc:1448:  use_threebody_kept_list_ = false;
src/ModelSpace.cc:1452:bool ModelSpace::IsThreeBodyTripleKept(int p, int q, int r) const
src/ModelSpace.cc:1454:  if (!use_threebody_kept_list_) return true;
src/ModelSpace.cc:1497:        if ( !IsThreeBodyTripleKept(p,q,r) ) continue; // D2 kept-triple cut
src/ModelSpace.hh:270:   bool use_threebody_kept_list_ = false;
src/ModelSpace.hh:416:   void SetThreeBodyKeptTriples(const std::set<std::array<int,3>>& triples);
src/ModelSpace.hh:417:   void ClearThreeBodyKeptTriples();
src/ModelSpace.hh:418:   bool IsThreeBodyTripleKept(int p, int q, int r) const;
src/ThreeBodyStorage.cc:205:  if (!modelspace->IsThreeBodyTripleKept(a, b, c)) {
917:  auto apply_threebody_cut = [&]()
944:    std::cout << "THREEBODY_CUT file=" << tb_cut_file << " triples=" << modelspace_imsrg.threebo
979:     apply_threebody_cut();
991:    apply_threebody_cut();
1003:    std::cout << "THREEBODY_STORAGE channels=" << tb_nch << " kets=" << tb_nkets << " elements=
```
Also: copy ctor, move ctor, copy assignment, move assignment in ModelSpace.cc copy the two new members; Parameters.hh gets threebody_cut ("none") and threebody_cut_file ("").
- Cut applied in imsrg++.cc in both branches (truncated IMSRG space: right after SetReference, before HNO.Truncate; else branch: before HNO.SetModelSpace). Any value other than none/file prints an error and exits 1; a missing file also exits 1.
- THREEBODY_STORAGE prints (only if IMSRG3) after the if/else: channels, sum of channel ket counts of modelspace_imsrg, elements = HNO.ThreeBody.Dimension() (pn MatEl.size()), bytes = elements*sizeof(double) (derived; pn storage is double).

## Other places that look up a 3-body ket and could throw for a missing ket (list only)
- ModelSpace.hh:434 GetKet3Index (Ket3IndexLookup.at); ThreeBodyChannel.cc:49 GetLocalIndex (KetMap.at); ThreeBodyStorage.cc GetKetIndex_withRecoupling (called at Commutator232.cc:758, Commutator331.cc:514).
- Prestored pair/triple bases (GetLocalIndexForPQ / ForP) in Commutator232.cc:855-870, 1107-1265 and Commutator331.cc:680-681 (filtered by e3max, not by the kept list).
- Direct GetME_pn / three-body element accessors in Commutator.cc (many sites, e.g. 2659-2670, 4767-4849, 6110-6137, 8927-9322, 9981-10270, 11221-11338), checked by grep only, not each read.
- The second three-body allocation in imsrg++.cc (final BCH, "Constructed H3", SwitchToPN_and_discard after SetE3max(new_E3max)) calls Setup3bKets again; the kept list persists in the model space, so it stays in force there (not verified).

## Notes
- Initializer-list order of the new members (after dE3max) differs from declaration order (before dE3max): may give a -Wreorder warning, harmless.
- Not compiled; compile errors, if any, will appear in the build job log.
