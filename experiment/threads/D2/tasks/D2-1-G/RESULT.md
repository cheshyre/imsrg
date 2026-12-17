The independent three-body counter `tools/count3b.py` is written, its self-test prints PASS, and it gives 13468 kets / 2314472 elements (emax=3, emax3b=3, e3max=9) and 2186 kets / 78531 elements (emax=4, emax3b=2, e3max=6) with no cut.

Task D2-1-G. Done check: pass (`python3 .../tools/count3b.py --selftest` printed PASS; both COUNT lines below were produced by running the script).

| What | Value | Kind | Source file |
|---|---|---|---|
| COUNT emax=3 emax3b=3 e3max=9 metric=none | `COUNT channels=80 kets=13468 elements=2314472 bytes=18515776` (1540 kept triples) | derived (script output) | tools/count3b.py |
| COUNT emax=4 emax3b=2 e3max=6 metric=none | `COUNT channels=56 kets=2186 elements=78531 bytes=628248` (364 kept triples) | derived (script output) | tools/count3b.py |
| Same, with twoJ cap 6*emax3b+3 (`--jcap full`), first case | channels=81 kets=13469 elements=2314473 | derived | tools/count3b.py |
| Element formula | scalar operator: sum over channels n(n+1)/2, 8 bytes (double) | read from source | src/ThreeBodyStorage_pn.cc:89-101, hh:11 (per storage doc) |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/tools/count3b.py, /pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/tasks/D2-1-G/RESULT.md.

Not done or not verified: metric branches (occnat, thesis, dE) and `--occ`/`--triples-in` run only as smoke test (dE, eps=4: kets=8513 of 13468), not compared against the C++ count. The count was not compared with imsrg++ output. Assumptions (also in the script header): (a) the "Pauli-type exclusions of stretched states" in CheckChannel_ket are not modelled, so the count is an upper bound by that amount; (b) channel twoJ cap taken as 6*emax3b+1 from the doc (default `--jcap doc`; the physical maximum 6*emax3b+3 differs by 1 ket in case 1, see table); (c) O16 reference = 0s,0p3/2,0p1/2 occupied for both species; thesis/dE definitions as in cut-design.md, e_F = highest occupied e per tz; (d) orbit order read from ModelSpace.cc Init (N ascending, l descending, j2=2l+1 first, proton first), energy e=2n+l; operator assumed scalar (only diagonal channels stored).

Notes: Self-test emax=0 has the by-hand count in a comment (doc cap: 2 channels, 3 kets, 4 elements; full cap: 3, 4, 5). The doc cap drops the twoJ=3 ket at emax3b=0, which looks like a possible off-by-one in the doc or the code; not followed up.

Next: compare COUNT with the "number of 3-body states kept: n out of ntotal" line of a no-cut imsrg++ run at the same emax/e3max (the code prints kets, per channel); a mismatch beyond the CheckChannel_ket exclusions or the twoJ cap needs a look.
