# Result

USAGE.md and BUILD.draft now point to build 97a9ca8 (commit 97a9ca8d); `grep -c 654e758` gives 0 for both files (measured), and all 14 file:line references in the parameter table were checked at 97a9ca8d with none moved.

## Checks at 97a9ca8d (git show 97a9ca8d:src/<file>, measured)
- Parameters.hh:120 threebody_cut, :121 threebody_projection, :122 threebody_cut_file, :123 threebody_cut_write, :141 threebody_cut_eps: ok
- imsrg++.cc:940 (dispatch 940-971), :612 (NO setup), :995 (separate IMSRG space), :1027 (apply_threebody_cut call), :959 eps, :961 write, :974/978 file open, :919/943 projection: ok
- ThreeBodyCut.cc:72 (writer open error message; writer ofstream at :69): ok
- Commutator.cc:449, Operator.cc:967, ThreeBodyME.cc:468, imsrg++.cc:1082: ok
- Not found: none.

## Edits
- BUILD.draft: path -> builds/97a9ca8, "DRAFT, checks not complete" kept.
- USAGE.md: commit and binary path updated; added "Fixes in this build" (dba03885 ThreeBodyChannel.cc; 97a9ca8d ThreeBodyStorage_pn.cc; the F-D2-009 sentence, fix9 pending); "Status of the checks" replaced by a pointer to experiment/threads/D2/ANSWER.md (no numbers copied; the old copied paragraph and F-D2-006 note were removed).
- Files: /pscratch/sd/h/heinzm/nat-study/products/D2/USAGE.md, BUILD.draft

## Notes
- The commit hash 654e7585 (string-parameter build fix) contains the substring 654e758, so the done check forced me to drop it from the commit log line in USAGE.md; it is described there as "the commit just before dba03885".
- The "Known limits" section was left as is (it still says the KetMap crash is not understood; that is fixed by dba03885). Not edited as the card did not ask.
