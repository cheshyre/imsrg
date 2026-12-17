# Result D2-1-F

All N7 terms that fetch a 3-body element or ket for a triple not taken from a channel ket list now read an absent (not kept) triple as zero; committed as db6b707b in /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/kept and build job 63358358 submitted (PENDING at submit time). Nothing was compiled or run, so none of it is tested.

## Numbers and facts
- Commit `db6b707b` "D2: N7 commutators read absent 3-body kets as zero; default unchanged" on top of 0792f8b9 (measured, git log).
- `git diff HEAD~1 --stat`: Commutator.cc, Commutator232.cc, Commutator331.cc, ThreeBodyStorage.cc; 15 insertions, 9 deletions (measured).
- Build job 63358358 (nat-D2-build-db6b707, 0.125 node-h), binary /pscratch/sd/h/heinzm/nat-study/builds/db6b707/libsci-zen3/imsrg++, usable when /pscratch/sd/h/heinzm/nat-study/builds/db6b707/CHECK shows reference values (measured, nat.py build/jobs output).
- No existing OccNat3Cut/dE3max/E3max test changed. With the list off, `IsThreeBodyTripleKept` returns true, so every added test is true (derived from the code, not run).

## Guards (file:line in the committed tree)
| Term | Location | What it guards |
|---|---|---|
| comm330ss | none | bra and ket triples come from the 3-body channel ket lists (all kept); no lookup of constructed triples. No change. |
| comm231ss | Commutator.cc:2658 | triples (c,d,i) and (a,b,j) before X3/Y3 GetME_pn (xcdiabj, ycdiabj); else element stays 0 |
| comm231ss | Commutator.cc:2668 | triples (a,b,i) and (c,d,j) before xabicdj, yabicdj |
| comm132ss | Commutator.cc:2993 | triple (k,l,a) of the summed orbit a: skip (`continue`) |
| comm132ss | Commutator.cc:3017 | triple (i,j,b) of the summed orbit b: skip |
| comm133ss (active, 6181) | Commutator.cc:~6297 (line before `Z3.IsKetValid`) | replaced triple (I,J,K): skip, before GetKetIndex_withRecoupling |
| comm223ss (active, 7045) | none | bra and ket from Z3 channel ket lists (kept); inputs are 2-body only. No change. |
| comm331ss (Commutator331.cc) | :537, :560, :594, :630 | kept test added in both counting and filling loops of `From2BAnd1BBasis` and `MinFrom2BAnd1BBasis` (prestored 3-body bases, next to the e3max test) |
| comm232ss (Commutator232.cc, both impls) | :781, :800 | same, in `ThreeBodyBasis::From2BAnd1BBasis` (counting and filling); both PrestoreBases and PrestoreBasesFull use it |
| GetKetIndex_withRecoupling | ThreeBodyStorage.cc:~246 | after the E3max early return: `if (!IsThreeBodyTripleKept(a,b,c)) return ch;` with empty ket/recoupling lists (zero element), so neither `GetKet3Index` nor `GetLocalIndex` (`.at`) is reached for an absent triple. The "Warning: Accessing matrix element that is 0 by truncations" print is now suppressed when the cause is only the kept list (ThreeBodyStorage.cc:231). |

## Remaining, not changed
- `GetKet3Index` and `ThreeBodyChannel::GetLocalIndex` themselves still throw for an absent triple if called directly; all callers found in the N7 paths are now guarded or go through GetKetIndex_withRecoupling (read from code, not tested).
- `GetME_pn` / `GetME_pn_TwoOps` already return 0 via `IsKetValid` -> `IsKetInEMaxTruncations`, which contains the kept test since commit 0792f8b9 (ThreeBodyStorage.cc:205); the explicit guards above are redundant there but make the intent visible.
- In the 232/331 bases the pair bases (`basis_ab_e3max` etc.) are not filtered by the kept list; absent triples drop out because mat_3b entries for them are never filled and stay 0 (read from Commutator232.cc:840-905, Commutator331.cc:680-700, not run).
- Other GetME_pn call sites in Commutator.cc outside the N7 terms (e.g. older/non-dispatched variants) were not touched.

## Notes
- Not compiled; compile errors, if any, will appear in the build job log.
