Done: the knowledge file on NAT construction is written with all seven required sections (plus one on the OBDM file), each citing file:line.

Task D1-1-A. Done check: pass (file exists; section headings and file:line citations in each section confirmed by grep/read of the file).

| What | Value | Kind | Source file |
|---|---|---|---|
| Sections present | 7 required + 1 extra | measured | experiment/threads/D1/knowledge/nat-construction.md |
| rho convention | per m-substate, hole = 1, in HF basis | derived (code read) | src/HFMBPT.cc:565-566, 675, 760, 898 |
| OBDM convention | per m-substate, trace sum (2j+1) gamma_ii = A; same as rho | derived (code read) | src/imsrg_util.cc:820-853 |
| Saved matrix | C_HO2NAT in `<intfile>C.mat` (NAT), occ_nat in `_occ_nat.dat` | derived | src/imsrg++.cc:1802-1827 |

Jobs submitted: none.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/knowledge/nat-construction.md; this file.

Not done or not verified: some line numbers are approximate (a few cited as ranges read once); `arma::save` format; whether ModelSpace::Init resets occ_nat; the small-to-large orbit label map (2n+l<=emax) in Init; back-transformation formula derived, not tested numerically. These are marked in the file.

Notes: In UseHFForHoleStates, Occ and occ_nat keep the pre-orthogonalization eigenvalues (HFMBPT.cc:1053-1059 region); not followed up.

Next: write the removed-norm print at HFMBPT.cc:1011-1016 and the C_HF2NAT dump next to imsrg++.cc:1824.
