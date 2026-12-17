crash10 (8 runs, emax 10) is submitted as job 63362133 (nat-Q4-crash10-000, PENDING), and the code review found no fixed-size array indexed by step size, ||Omega|| or ||H|| between flow step 0 and step 1; the BCH coefficient arrays are bounds-guarded.

Task Q4-3-A. Done check: pass (`nat.py jobs --thread Q4` lists 63362133 nat-Q4-crash10-000 PENDING, 2.0 node-h requested).

| What | Value | Kind | Source file |
|---|---|---|---|
| crash10.txt run lines | 8, ids unique, none used in other run dirs or run sets | measured | experiment/threads/Q4/runsets/crash10.txt, /pscratch/sd/h/heinzm/nat-study/runs/Q4/ |
| 2bme/3bme files vs intb0.txt | same 2 files (2bme) and same 2 files (3bme) per interaction; extra value 3bme=none only in the two nnonly lines (intended) | measured | runsets/crash10.txt, runsets/intb0.txt |
| Job | 63362133, cpu-8x16, 02:00:00, 1 node | measured | nat.py bundle / jobs output |

Code paths between "i = 0" print and the "i = 1" print (Solve_magnus_euler, src/IMSRGSolver.cc:243-316; derived from reading the source, not verified by running):

1. src/IMSRGSolver.cc:261-262, generator.Update(FlowingOps[0],Eta) is done before the print at step 0; the step-0 print (WriteFlowStatus, :251-252) comes after it, so the generator at step 0 is fine. The crash is therefore in the first loop pass, lines 255-300.
2. IMSRGSolver.cc:265, `norm_omega > omega_norm_max` -> NewOmega() (:45). Omega is 0 at step 1, so not taken at the first step. With NSmagnus omega_norm_max=50000 (imsrg++.cc:289-292), so NewOmega is never called there; with plain magnus (omega_norm_max=2.0) it is called when ||Omega|| grows. NewOmega does Omega.emplace_back(Eta) (:93, allocation of a full Operator, size set by the model space, not by the norms).
3. IMSRGSolver.cc:279, ds = min(norm_domega/norm_eta, norm_domega/norm_eta/(norm_omega+1e-9), omega_norm_max/norm_eta, ds_max). ds is only a double used as a scale factor; no array or loop depends on it. With ||H|| = 16843 and ||Eta|| large, ds is tiny but never an index.
4. IMSRGSolver.cc:286 -> Commutator.cc:732 BCH_Product(Eta,Omega). Fixed arrays bernoulli[9] and factorial[9] (Commutator.cc:739-740) indexed by k at :775; k is guarded by `if (k >= bernoulli.size()) break` (:779) so max k=8; safe. Loop bound `while (nxy > bch_product_threshold)` (:768, threshold 1e-4) and the [X,[X,Y]] term decided by `nxy*nx > bch_product_threshold` (:760) depend on norms; each pass allocates one Nested Operator (:754, :781), so memory grows with the number of terms (at most 8 commutators).
5. IMSRGSolver.cc:291/295 -> Commutator.cc:570 Standard_BCH_Transform. Loop bound max_iter=40 (:577) with break on `OpNested.Norm() < epsilon` (:644); epsilon = nx*exp(-2*ny)*1e-9/(2*ny) (:618). Large ny (here ||Omega|| up to omega_norm_max) makes epsilon underflow toward 0, so the loop can run all 40 nested commutators (the "Warning: BCH_Transform didn't converge" path, :652-653). It allocates one OpNested per pass plus OpOut; no fixed-size array. Memory/time are decided by the term count; factorial_denom (:600, :639) is a running double, not an array. If ny == 0, an early return happens (:583); otherwise ny tiny gives epsilon = inf-like and the loop breaks at i=1.
6. Commutator.cc:637 Commutator(Omega,OpNested) -> the commutator routines (comm110ss ... comm222_pp_hh, imsrg++ 3N parts) were not read; whether they have size-dependent buffers at emax >= 10 (e.g. 3-body storage, no2b files with e3max=24) is not established.

Conclusion: nothing in the step-size/norm-dependent code at the solver level indexes a fixed array out of range. The candidate causes remain (a) stack/heap exhaustion or an out-of-range index inside Commutator() at emax >= 10 (not examined), or (b) a memory overflow in the first BCH_Transform with the 40-term path. The crash10 variants separate these: dsmax/ds_0 changes (rows ds025, ds025s001) change step size and ||Eta||*ds; nsmag changes omega_norm_max; nnonly removes the 3N part.

Jobs submitted: 63362133 nat-Q4-crash10-000 (8 runs, run dir /pscratch/sd/h/heinzm/nat-study/runs/Q4/crash10).
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q4/lead/experiment/threads/Q4/tasks/Q4-3-A/RESULT.md.

Not done or not verified: job outcome (pending); the Commutator() routines themselves (not read, beyond the 30-minute scope); no run was made to confirm any code path.

Notes: line numbers 261-262 and 251-252 in item 1 are approximate (derived from reading a 25-line excerpt); items 3-5 line numbers were checked by grep.

Next: when crash10-000 finishes, read the out.txt/time.txt of the 8 runs to see which variant survives step 0, then read the commutator routines for the failing configuration.
