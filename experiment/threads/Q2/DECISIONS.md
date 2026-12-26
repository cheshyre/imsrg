# Decisions of thread Q2

## Cycle 1, 2026-12-17T21:07Z

1. **Started at hour 8 on the director's ACTIVATE**, not at hour 72. Reason: DIRECTIVES.md (Q2 section) activates Q2 and makes T4 the first item.
2. **T4 needs a code change**: imsrg++ has no option to scale the interaction (grep of src/imsrg++.cc for "scale": none). Add `scale_interaction=<lambda>` (multiplies the bare 2N and 3N matrix elements, not Trel), on top of D1's tested build e8c2cef merged into nat-experiment/Q2 (needed for `NAT_write_density`). Reason: smallest change that gives a clean perturbative limit; HF is redone at each lambda, MP2 and IMSRG(2) densities are compared in that HF basis.
3. **T4 metric by block.** The MP2 density of imsrg++ (unrelaxed, from first-order doubles) has hole-hole and particle-particle blocks at O(lambda^2); the IMSRG(2) density also has a particle-hole block at O(lambda^2) (second-order singles). T4 passes when ||rho_IMSRG - rho_MP2|| / ||rho_MP2 - rho_HF|| over the hh and pp blocks falls roughly linearly with lambda towards 0. The ph block is reported separately and is not part of the pass criterion.
4. **Only HF-basis densities with e_big = e_dens** (directive Q2.2; D1 transform fails). Sets now: e_big 8 -> e_small 6 (16O, 40Ca, plus 16O for the four other interactions), and e_big 10 -> e_small 6, 8 for 16O from runs/Q1/d10/O16_EM1820_B0_ebig10_edens10 (rc 0, not yet published by Q1; read-only use of its raw output, after the trace check).
5. **B1 and B2 are rerun at the same e_big as B4/B5** (8 and 10), with the same build. Reason: Q4's B1/B2 are at e_big 14, so they are not at equal settings with B4/B5. Q4's runs are reused for the references (ref14 16O, ref12 40Ca/48Ca, intref14) and B0 (b0small, ref12 e10). This is not a repetition: Q4 has no B1/B2 at e_big 8 or 10 for these cases.
6. **Build for all B1/B2/B4/B5 runs: products/D1/BUILD (e8c2cef)**, default solver settings (as Q4), density read with `NAT_density_file=... NAT_density_basis=HF` (as Q3's pilots q3-l3p-*).
7. **HF phase risk.** A density read in the HF basis is only valid if the reading run's HF orbitals have the same signs as the writing run's. The e8 B0 densities were written by the GPU build (gpu2), the readers use e8c2cef (CPU). Card Q2-1-B tests this on Q1's hard8cpu vs hard8gpu densities before the B4/B5 sets are submitted.
8. **Own-build e8 densities (d8own) before p8.** Q2-1-B could not decide the phase question (Q1's hard8cpu/hard8gpu runs are not like-for-like: NAT 14 vs HF 8). Writing the 6 B0 e8 densities with the reading build e8c2cef removes the risk for 2.5 CPU node-hours; comparing them with Q1's GPU files is then the phase test itself. p8 waits for d8own (--after).
9. **p10o reads Q1's d10 density (baseline CPU build) with e8c2cef (CPU, same libsci-zen3 toolchain)** without an own density: an own e10 density costs about 4.7 h per run. Risk accepted for a pilot; it is checked by comparing my d8own files with Q1's planned CPU rerun of the B0 e8 densities (director Q1.3), or by an own e10 density if that comparison shows sign flips.
10. **Reference for the pilot sets = B0 (HF, IMSRG(2)) at e = e_big of the set** (e8 for p8, e10 for p10o), alongside the large-space reference (16O e14, 40Ca e12; Q2-1-D). Reason: it measures exactly the truncation error from e_big to e_small that B1/B2/B4/B5 differ in, and it exists for all six systems (d8own writes it at e8 with the same build; Q4 b0small/ref12 have e8/e10). DN2LOGO394 and NNLOsat have no B0 reference above e8 (Q4 e10+ rc 139; Q2-1-D), EM2.0/2.0 and EM2.2/2.0 none in Q4.
11. **No e_big 10 sets for DN2LOGO394 / NNLOsat yet.** Q4's B0 e10/e12 runs of both crash (rc 139, Q2-1-D; the crash D1 is assigned), so an e10 density for them would very likely crash too. The hardness item at e_small 8 waits for D1's crash fix. 40Ca DN2LOGO394 (charter item 5) has no e8 density yet: add to the next density set.
12. **Queue depth below 48 h is accepted this cycle**: everything that can run without the T4 build, Q1's d10 (40Ca, 48Ca) or D1's crash fix is submitted (d8own, p8, p10o).

## Cycle 2, 2026-12-17T23:07Z

1. **Build b6b96cc failed at compile** (builds/b6b96cc/libsci-zen3/make.log line 101: `arma::mat has no member named 'norm'` at src/imsrg++.cc:552, my scale_interaction warning). Fixed by the lead (one-line change to `arma::norm(Hbare.OneBody, "fro")`, commit 47d593f) instead of a worker card. Reason: a one-token compile fix of Q2's own commit; a card would cost more than the fix. Rebuild job 63386901.
2. **t4 is not submitted this cycle**: nat.py refuses a bundle whose binary does not exist yet, even with `--after` (REFUSED: binary not found for builds/47d593f). It is submitted next cycle with build 47d593f; NEXT=jobs wakes Q2 when the build finishes.
3. **Steering (2026-12-17, perturbative triples)**: Q2 uses no triples; no change of plan.
4. **Cards this cycle are preparation only** (T4 analyzer, 40Ca/48Ca e_big 10 run list, comparison table script), because no pilot job has run yet. Queue depth stays below 48 h: everything else waits for inputs (T4 build, Q1 d10 still RUNNING, D1 crash fix and transform).
5. **Q2 ratios are reported against both B1 and B2** (directive Q3.1 / F-Q4-004 make B2 the main MP2 basis); the charter criterion is stated against B1 and stays the verdict criterion.
6. **p10ca submitted this cycle** (jobs 63387159, 63387160; cpu-8x16, 2:30:00, build e8c2cef as p10o). Reason: Q2-2-B found both Q1 d10 densities (Ca40, Ca48 B0 e10) with rc 0 although the d10 job still runs; lead check: traces 40 and 48 (measured, awk over the OBDM files, gamma*(j2+1)). Time limit: no measured cost for 40Ca/48Ca NAT 10 -> 8; 16O IMSRG(2) e10 is 42 min at cpu-16x8, 48Ca about 2x, so ~85 min x 1.5 ~ 2.1 h, rounded to 2:30.
7. **T4 hole definition** in tools/t4_analyze.py is a closed-shell filling rule (files carry no HF occupations); valid for the 16O T4 set.

## Cycle 3, 2026-12-18T02:07Z

1. **Build 47d593f is rejected; its TIMEOUT was a wrong result, not a short time limit.** The binary compiled, but the check run (Minnesota, emax 4) had EHF = +210.0854925 instead of -104.7160805 and its flow diverged until the time limit. Cause: `scale_interaction` was registered in `string_par` but read with `parameters.d()`, so it was 0 (check.log prints "scale_interaction = 0"). It must not be used for any run. No run used it.
2. **T4 is redesigned: `scale_interaction` is replaced by `scale_residual`** (supersedes cycle 1, decision 2). Reason: the accidental lambda = 0 run shows that scaling the bare interaction does not reach a perturbative limit. The two-body part of Trel stays at full strength (EMP2 = -3.99323399 MeV at V = 0) and the IMSRG(2) flow diverges. New form: H(lambda) = E_HF + F + lambda*Gamma in the fixed HF basis of the full interaction, with Gamma the normal-ordered two-body part. The same factor enters the MP2 density. HF basis and single-particle energies are then the same at every lambda.
3. **MP2 density is recomputed at each lambda**, not scaled by lambda^2 from lambda = 1. Reason: HFMBPT.cc DensityMatrixPP/HH use a level-mixing form (sqrt(t+e^2)-e)/sqrt(t+e^2), equal to MP2 only at leading order in lambda^2.
4. **T4 metric and pass criterion unchanged** (cycle 1, decision 3). Added sanity checks: E_HF equal at all lambda; initial EMP2 proportional to lambda^2 in the basis=HF runs.
5. **Rebuild a2e0edd** (job 63393870) carries scale_residual. t4 is bundled when its CHECK shows EHF = -104.7160805 and Core Energy = -142.649636.
6. **HF sign question closed; densities of the GPU build are used directly** (resolves cycle 1, decisions 7 to 9). Measured this cycle: Q1's CPU e8 densities (runs/Q1/b0e8sb, build e0f6d48) against its GPU ones (d8gpu, hard8gpu_O16), 16O, five interactions, and e10 EM1.8/2.0 (d10 against hard10gpu): 0 sign flips, largest element difference 1e-15.
7. **Cancelled d8own (63382344), p8 (63382353), d8ca394 (63382451), p8ca394 (63382454), all still pending.** Reason: d8own and d8ca394 would repeat densities that Q1 has, and held p8 and p8ca394 behind a dependency. Replaced by p8b, which reads Q1's files.
8. **p8b is extended to 96 runs** (3 full nodes): the old p8 and p8ca394 cases, plus 48Ca, plus 40Ca with the three other interactions, plus 16O at hw 12 and 20 (NNLOsat 12 and 14; INPUTS.md assigns this to Q2). Reason: the densities exist and the bundles are full.
9. **p10h submitted now** (16O hard interactions and 40Ca DN2LOGO394, e_big 10, e_small 6 and 8). Supersedes cycle 1, decision 11: Q1's e10 densities for these finished with rc 0 on the GPU build. Only e_small <= 8 is run; the crash seen for hard interactions at e_small >= 10 stays with D1.
10. **e_small 10 waits for Q1's d12.** nat.py only offers `afterok` dependencies that kill the job if d12 fails as a whole, so p12 (e_big 12, e_small 6, 8, 10) is submitted when the e12 density files exist.
11. **The "22 groups" in Q2-3-D.RESULT.md is a fault of its test file (hw left out), not of table.py.** Lead check with the real hw values: all 34 groups of p8b, p10h and p10hca get both references. The 40Ca DN2LOGO394 e10 row of b0_refs.csv, not hand-checked by the worker, agrees with its out.txt (lead check).
12. **Cycle closed without waiting for build a2e0edd** (pending). Reason: NEXT=jobs wakes Q2 when it finishes, and everything else that can run is submitted.

## Cycle 4, 2026-12-18T03:07Z

1. **Build a2e0edd accepted for T4**: CHECK shows EHF = -104.7160805 and Core Energy = -142.649636 (builds/a2e0edd/CHECK).
2. **t4 runs in the shared queue through `nat.py submit`** (job 63396204, 32 logical CPUs, 25 min), not as a full-node bundle. Reason: an emax 4 run of 16O takes about 4 s (runs/Q3/q3-tri-b0/tri-O16-B0-e4/time.txt), and our regular-queue jobs have been pending since 2026-12-17T21:14Z. Run directories have the same files as a bundle (tools/gen_t4_shared.py).
3. **p12 is split; B1 and B2 (p12mp, 12 runs) are submitted now**, B4 and B5 (p12im) when Q1's d12 densities have rc 0 (`tools/gen_p12.py --dens`). Supersedes cycle 3, decision 10 in this part. Reason: B1 and B2 read no density file. Build e8c2cef as in p10o and p10ca. Time limit 2:30: the 48Ca B2 12 -> 10 run took 59 min with 32 threads (runs/Q4/h4), about 90 min with 21 threads (derived), times 1.5.
4. **Lead did submission and generators without worker cards.** Reason: each is a few commands, smaller than a card.
5. **Gate G2 is met; B4/B5 runs count as production runs from now on.** T4 passed (F-Q2-001, checked), T1 to T3 are in F-Q1-001, T5 is in F-D1-001.
6. **Correction of cycle 1, decision 3**: the MP2 density of imsrg++ also has a particle-hole block at O(lambda^2) (HFMBPT.cc, DensityMatrixPH). The pass criterion stays on hh and pp as fixed before the runs; the ph block agrees at O(lambda^2) too.

## Cycle 5, 2026-12-18T04:07Z

1. **t4 (63396204) needs no new work**: the finished job reported to this cycle was evaluated and checked in cycle 4 (F-Q2-001).
2. **No backup runs for Q1's d12 (16O, 40Ca).** Estimate from the logs: density time at e10 (runs/Q1/d10) x ratio of the flow step times e12/e10 (2.83 for 16O, 2.43 for 40Ca) x ratio of operator transformations (504/322). It gives about 20 h for 16O and 32 h for 40Ca in total (derived), so ends near 2026-12-18T09Z and T21Z, inside the 48 h limit (2026-12-19T13:14Z).
3. **gen_p12.py --dens now works per nucleus.** Reason: 16O should finish about 12 h before 40Ca, and the 6 runs of 16O fill one cpu-6x21 node. The job d12 itself ends only with 40Ca, so every cycle must look at runs/Q1/d12/*/rc.
4. **48Ca B0 density at e12 submitted** (d12ca48, 63398877, GPU build, 24 h, 12 gpu node-hours booked). Reason: the charter asks for 48Ca after 16O and 40Ca, and no thread has this density. Time: 40Ca DN2LOGO394 at e10 took 2.5 h on GPU (runs/Q1/hard10gpu); scaled as in 2, about 11 h; with a factor 1.5 and margin, 24 h.
5. **Two GPU slots for d12ca48.** One slot gives 57472 MB (scontrol, 63391950), and an emax 12 HF run peaks at 59964088 kB = 58559 MB (runs/Q4/ref12 time.txt). The GPU build used about 0.2 GB more than the CPU build at e10.
6. **No subagents this cycle.** Reason: nothing to extract, and the two generators are a few lines each.
7. **No shared-queue copy of p8b/p10o.** Reason: they would repeat queued runs; the jobs that other threads submitted next to p10o started at 03:26Z and 03:32Z, so p10o should be close.

## Cycle 7, 2026-12-18T08:07Z

1. **Records of cycle 6 (cut off) reconstructed.** It found that all four 16O B4/B5 runs of p10o ended with rc 0 and no energy: the density trace misses 16 by 1.05e-8, and build e8c2cef exits above 1e-8 (p10o/em1820_o16_B4_eb10_es6/out.txt). It committed the fix (1e46cfc: limit 1e-6 for a density read from file, exit 1) and the rerun lists p8f and p10f. Both are used as they are.
2. **The fix goes through the new build, not through rescaled density files.** Reason: the inputs stay the raw files of Q1. The reruns are queued behind the build job with --after, and each job script stops if the CHECK digits are wrong.
3. **Reruns and e_big 12 go to the shared queue as half-node jobs** (tools/gen_shared.py). Reason: shared jobs of 04:26Z started at 07:38Z, while our full-node jobs of 02:11Z are still pending. p8b, p10h and p10hca stay queued, because their B1/B2 runs and part of their B4/B5 runs are needed.
4. **p12mp (63396226, 63396230) cancelled and replaced by p12s.** Reason: they were submitted without OMP_STACKSIZE=1G, and D1 advises resubmitting pending jobs with an IMSRG space of e 9 or more (products/D1/CRASH.md).
5. **No worker cards this cycle.** Reason: extraction and submission were a few commands with existing tools. The finding goes to a checker.
6. **Comparison pairs**: besides the charter's ratios to B1, report B5/B2, which changes only the density (checker of F-Q2-002).
7. **F-Q2-002 stays "likely"** although the checker confirmed all numbers, because D1 asks to wait for crashF before a verdict rests on e 10 and e 12 runs made without OMP_STACKSIZE=1G.

## Cycle 8, 2026-12-18T09:07Z

1. **Build 1e46cfc accepted**: CHECK shows EHF = -104.7160805 and Core Energy = -142.649636 (builds/1e46cfc/CHECK).
2. **40Ca B4/B5 and 48Ca B1/B4/B5 at e_big 12 are queued now, behind their density jobs** (63410727 after Q1's 63357525; 63410728 after 63398877). Supersedes cycle 3, decision 10, and the manual step in the plan. Reason: compute continues while agents are paused. Both density jobs end with exit code 0 even if a run inside fails, so gen_shared.py now makes each run check at run time that the density run has rc 0 and its file exists. If a density job hits its SLURM limit or is cancelled, the waiting job is cancelled and must be submitted again.
3. **48Ca B2 at e_big 12 is taken from Q4** (runs/Q4/h4). The argument lists agree with mine except for the basis and the names (diff at e_small 8). Its e_small 10 run was made without OMP_STACKSIZE=1G and stays provisional until D1's crashF.
4. **OMP_STACKSIZE=1G added to the pending d12ca48 job without resubmission.** Reason: its IMSRG space is emax 12, in the class of the known crash; the job calls job.inner.sh from disk at run time, so editing that file before the start is enough and keeps the place in the queue. Build and arguments are unchanged.
5. **p8b, p10h and p10hca are not resubmitted**: their IMSRG spaces are e_small <= 8, below the class of products/D1/CRASH.md.
6. **Time limits**: 48Ca 5:15 for three rounds (59 min with 32 threads at e_small 10 in runs/Q4/h4, about 90 min with 21 threads, derived); 40Ca 3:30 for two rounds.
7. **No worker cards and no finding this cycle.** Reason: the only newly completed job is the build; there is no new physics output to extract.

## Cycle 9, 2026-12-19T00:07Z

1. **A second measure next to the charter's ratio: the truncation error within each basis**, T(B) = E(B, e_small) - E(B, e_small = e_big). Reason: the same-space offset of IMSRG(2) (F-Q4-013) is as large as the errors at e_small 8 and 10, and B1 for NNLOsat lies below B0, so |error against B0| alone cannot separate the bases. The charter criterion stays as it is and is reported too.
2. **Equal-space sets added** (s8im, s10, s12im) for this measure.
3. **Build 43f9269 for all new sets, without waiting for D1's gates** (63454394, 63426646). Reason: D1 allows it (USAGE.md), and a dependency on a failed gate would cancel the gap queue. The gates are read before the p14 results are used.
4. **e_big 14 sets at e_dens 8, 10, 12 as full sweeps** (steering: no pilots before the gap). All go to the shared queue as half-node jobs.
5. **Frozen set** (directive Q2.4): the code accepts NAT_frozen with NAT_density_file (read in src/HFMBPT.cc at 43f9269: DiagonalizeRho uses the density that was read). The first run of fr8 tests it: B3 from the MP2 density file must equal B3. fr10 does not wait for this test, because the pending queue is slow.
6. **r12 cancelled (63458010) and joined to s10 in one job.** Reason: limit of 90 pending jobs for the study. The limit count is updated only by the driver's pulse, so the combined job was refused at 00:13Z; NEXT = asap to submit it.
7. **F-Q2-002 raised to established**: the references at e 10 repeat (F-D1-008, F-D1-010).
8. **No worker cards**: extraction, generator, and submission are a few commands. Two checkers, because both findings carry verdicts; their corrections are applied (F-Q2-004 was not confirmed in its first wording).

## Cycle 10, 2026-12-19T02:07Z

1. **s10-all submitted (63462775, shared, 128 CPUs, 14 h) after Q3's four jobs** (63462766 to 63462771) were seen in the queue, as the director's item 0 asks. The job holds ns10, s10 and r12, in this order.
2. **Magnus-scheme control ns10 added** (directive Q2.1): the 6 runs asked for, plus B1, B2, B4, B5 at 10 -> 10 without splitting. Reason for the 4 extra runs: they give the truncation error T(B) in the same scheme, and the set stays far below the limit of 4 node-hours (about 1, estimated from the wall times of p10o, p10f and ref12).
3. **ns10 uses build 43f9269 for all 10 runs; the default partners are older builds** (e8c2cef, 1e46cfc). The arguments differ only in omega_norm_max and names (the generator copies them).
4. **The limit is 14 h instead of 12 h**, for the added runs.
5. **No worker cards and no checker.** Reason: no run finished since cycle 9; the one table (data/steps.md) is arithmetic on checked energies and carries no verdict.

## Cycle 11, 2026-12-19T04:07Z

1. **No new jobs.** Reason: the director's directive allows nothing more from Q2 before the gap, and 19 jobs are queued.
2. **Q4's 12 -> 12 runs are used although their job (63408269) is still running.** Reason: each run used has rc 0, a Core Energy line, and a converged flow.
3. **tools/trunc.py replaces the separate tables for offsets.** Reason: table.py does not know e_dens and would mix the e_dens 8, 10, 12 runs of p14; trunc.py keeps them apart and drops runs whose density check fails.
4. **The charter ratio stays in the tables, but the verdict rests on T(B).** Reason: F-Q2-005, the B1 error at e_small 10 is almost all offset. For NNLOsat at 10 -> 8 no ratio is quoted, because the sign of the error changes with the reference (B0 at e 10 or e 12).
5. **No worker cards.** Reason: extraction with existing tools is a few commands. Two checkers, because both findings carry verdicts.

## Cycle 12, 2026-12-20T05:07Z

1. **All 14 pending shared jobs cancelled and replaced by full-node jobs in `regular`** (runs/Q2/full, tools/gen_full.py). Reason: `shared` started 3 of our jobs in a day, `regular` all of its jobs; the director's directive of cycle 5 asks for it. No run had started (no run.info), and each job was cancelled before its replacement was submitted. A first set of 7 replacements (63517665 to 63517671) was cancelled again within minutes, for items 2 to 4; eq12 (63517664) stayed.
2. **24 runs of p14* are not run:** Q4's b45 has them (same arguments, same density files by content, same build). Their empty run directories stay.
3. **B4 runs with e_small <= e_dens at larger e_big are not run** (F-Q2-008): they repeat the runs at e_big = e_dens exactly.
4. **EM2.0/2.0 and EM2.2/2.0 at e_big 14 dropped** (directive). Set p12n added: NNLOsat, 16O and 40Ca, e_big 12 -> 6, 8, 10, with B3 and BF, because s12im had no truncated partners. B3 and BF for NNLOsat 10 -> 10 added to s10.
5. **B4, B5, BF at e_big 12 for NNLOsat use e_dens 10** for now; the clean comparison at equal spaces is e_big 10. When Q1 publishes the 16O density at e_dens 12, repeat them with it.
6. **The verdict rests on T(B) in energy and radius**, the charter ratio is reported next to it.
7. **No worker cards.** Reason: extraction runs with existing tools. Two checkers for four findings, because they carry verdicts.

## Cycle 13, 2026-12-20T06:07Z

1. **The 21 cancelled jobs listed by the driver need no action.** They are the cancellations of cycle 12 (replaced by eq12, eq10b, p14a, eb12b, p14b); no run in them had started.
2. **This cycle waits for the six NNLOsat 10 -> 10 runs inside eq10b** (they were in or near the flow at 06:07Z), because they give T at 10 -> 8, the main open number of F-Q2-006. No new jobs: three jobs are pending, and they cover the plan.
3. **First unsplit run read:** 16O EM1.8/2.0 B0 e 8, -127.205519 MeV without splitting against -126.886485 with it, -0.319 MeV, both converged (runs/Q2/ns10/em1820_o16_B0_eb8_ns, runs/Q1/d8gpu/O16_EM1820_B0_ebig8_edens8). Q3 found the same shift (F-Q3-004). No finding file here; the pairs B1, B2, B4, B5 of ns10 decide G5.
4. **ns10s submitted (63521264, one full node, limit 5 h): NNLOsat 16O without splitting of Omega**, 16 runs. Reason: the checker of F-Q2-009 names the splitting as the strongest untested alternative for the only case with a clear gain; ns10 covers EM1.8/2.0 only. An earlier unsplit NNLOsat run at e 10 crashed (runs/Q4/crash10/nnlosat_o16_B0_e10_nsmag, rc 139); ours run with OMP_STACKSIZE=1G.
5. **No worker cards.** Reason: the extraction runs with existing tools. One checker for the one new finding.

## Cycle 14, 2026-12-20T10:07Z

1. **All unsplit runs used only after a convergence check** (tools/conv.py: 118 runs of ns10, ns10s, s10, s12im, p14*, p12n, r12, 0 flagged).
2. **G5 and G6 read:** the ratios of T survive without splitting of Omega; the equal-space offsets of B2, B3, B5 against B0 do not. Therefore T stays the measure for the verdict, and the error against B0 is quoted from unsplit runs where they exist.
3. **cx10 submitted (63529005, one full node, limit 6.5 h, 40 runs, build 43f9269).** Contents: 40Ca EM1.8/2.0 unsplit (B0, B1, B2, B4, B5 at 10 -> 10, 8, 6), 16O EM1.8/2.0 unsplit at e_small 6, 16O NNLOsat BF unsplit, 40Ca NNLOsat at e_big 10 (default splitting; all six bases in equal spaces, B1 and B4 also unsplit). Reason: the charter asks for the error against a reference in 40Ca, and there only split runs exist; 40Ca NNLOsat has no truncation error in equal density spaces beyond 8 -> 6. Arguments are copies of existing runs (diffs read for 8 of them). Limit: about 4 h estimated from the wall times of s10 and ns10, times 1.5.
4. **NNLOsat runs at e_big 12 with e_dens 10 are not used for T ratios** (T(8) of B5 is 840 against 401 keV for B2). Reason: the density does not cover the space; they go into the e_dens finding (F-Q2-012) instead.
5. **No worker cards.** Reason: the extraction runs with existing tools in seconds. Two checkers for three findings, because they carry the verdict.
6. **Corrections of both checkers applied** to F-Q2-010, 011, 012. The rule "e_dens at least 2 shells above e_small" is withdrawn: the table contradicts it.

## Cycle 15, 2026-12-20T11:07Z

1. **c48 submitted (63532985, one full node, limit 4.5 h, 15 runs, build 43f9269):** 48Ca B4, B5 at 12 -> 12 and the unsplit control at e_big 10. Reason: the charter asks for 48Ca after 40Ca; B1 and B2 at 12 -> 12 exist in Q4, so two runs complete T there; the control fills the node and treats 48Ca like 40Ca. Limit: about 3 h estimated from the same runs in 40Ca and from 9893 s for B2 at 12 -> 12, times 1.5.
2. **Finished runs of eb12b are used although the job still runs**, if rc is 0 and the flow converged.
3. **The consequence of F-Q2-014 is replaced** after the check: B4 was not run at e_small 10, and at e_small 8 the loss comes from the density space.
4. **40Ca NNLOsat at 12 -> 8 is not used for T ratios** (e_dens 10 does not cover the space, as in cycle 14, item 4).
5. **No worker cards.** Reason: the extraction runs with existing tools in seconds. One checker for two findings.

## Cycle 16, 2026-12-20T12:07Z

1. **d12o and d12ca submitted (63537295, 63537296; one full node each, limits 3.25 h and 4 h, 24 runs, build 43f9269):** NNLOsat in 16O and 40Ca, B4, B5, BF at e_big 12 -> 12, 10, 8, 6 with e_dens 12. Submitted now with a dependency on Q1's density jobs, not after publication. Reason: compute then continues while agents are paused, and the job script checks that the density run has rc 0. Limits: the longest runs took 1.9 h (16O) and 2.4 h (40Ca) at e_dens 10, times about 1.6.
2. **40Ca is included** (the charter names NNLOsat for 16O only). Reason: F-Q2-014 says B5 loses 3 MeV at e_small 10 with e_dens 10; only e_dens 12 shows whether the density or its space is the cause.
3. **No new finding and no checker.** Reason: cx10 and c48 are unfinished; the T ratios that carry the verdict need their runs at e_small 8 and 6. The added row of F-Q2-014 is marked unchecked.
4. **No worker cards.** Reason: the extraction runs with existing tools in seconds.

## Cycle 17, 2026-12-20T14:07Z

1. **cx12 submitted (63540099, one full node, limit 9 h, 13 runs, build 43f9269):** 40Ca EM1.8/2.0 at e_big 12 without splitting of Omega. Reason: the only calcium gain for this force (T(10) ratios 0.80, 0.74) is split only, and 48Ca does not show it (0.95, 0.92). Limit: split 12 -> 12 runs took 2.2 to 2.7 h, unsplit runs take about 2.2 times longer, so about 6 h, times 1.5.
2. **cn10 submitted (63540100, one full node, limit 4.5 h, 21 runs):** 40Ca NNLOsat B0, B2, B5, B3, BF and DN2LOGO394 B1, B4, B2, B5 at e_big 10 without splitting. Reason: so far only the pair B4/B1 is tested for NNLOsat, and B5 and B3 carry the recommendation; DN2LOGO394 fills the node.
3. **Calcium errors against B0 are quoted from the unsplit runs** (F-Q2-015), as for 16O.
4. **No worker cards.** Reason: the extraction runs with existing tools in seconds. Two checkers, because the findings carry the verdict. F-Q2-016 was not confirmed in its first wording; all corrections are applied, the corrected text was not checked again.
5. **The thread closes at hour 120 at the latest without the e_dens 12 runs** if Q1's densities are not there. Reason: the verdict does not rest on them, and the charter's date is hour 132.

## Cycle 18, 2026-12-21T00:07Z

1. **cx12 and cn10 used** (34 runs rc 0, tools/conv.py 0 flagged). F-Q2-011 is not corrected: the unsplit T(10) ratios in 40Ca (0.81, 0.75) equal the split ones (0.80, 0.74). Only its offset share is qualified by scheme (update appended).
2. **One finding (F-Q2-017) and one checker.** Reason: it closes G5 and G6 for 40Ca, which the verdict rests on.
3. **One worker card (Q2-18-A): the final T table** the director asks for (DIRECTIVES Q2 item 4). Reason: it is a bounded parsing job; ratios.md already holds the numbers.
4. **No new compute jobs.** Reason: director's directive Q2 item 1 (no sets beyond d12o, d12ca); the verdict does not need more.
5. **d12o not yet resubmitted.** Q1's run runs/Q1/hard12cpu/O16_NNLOsat_B0_ebig12_edens12 has no rc yet (flow at s = 33.9, dE ~ 1e-11 per step at 00:10Z). NEXT is `at 2026-12-21T04:30Z` as the director asks; then PLAN item 4.
6. **F-Q2-017 not confirmed in its first wording** (checker: all numbers reproduced; "0.02" should be 0.03, split DN2LOGO394 B5/B2 is 0.81, run attribution wrong, caveats missing: densities come from split B0 flows, split comparisons mix builds). All corrections applied; corrected, not rechecked (directive 5). The verdict is unchanged: no 40Ca case reaches 30% in T.

## Cycle 19, 2026-12-21T05:07Z

1. **ANSWER checked as a whole now, not after d12o** (PLAN item 5). Reason: the density was not finished, and the verdict does not rest on it. The check did not confirm the first paragraph: it left out the 16O cases in which B5 meets the charter criterion, the 16O and medium-force gains in T, the radius gain at e_small 6, and the loss with e_dens 10. Rewritten; corrected, not rechecked (director, all threads, item 5). Direction of the verdict unchanged.
2. **Ratios in data/final_table.md come from T, not from the rounded ratio column.** 11 ratios move by 0.01; no T value changes.
3. **d12o not resubmitted yet:** runs/Q1/hard12cpu/O16_NNLOsat_B0_ebig12_edens12 has no rc at 05:27Z. Q1 derives its end between 04:09Z and 05:34Z. NEXT is 06:00Z. Not started without the density: the job script would refuse every run.
4. **No new compute jobs, no task cards.** Reason: director's directive Q2 item 1; the extraction and the table fix run in seconds.
5. **NEXT moved from 06:00Z to 07:00Z.** At 05:48Z the run has neither a density file nor rc, past Q1's derived end (05:34Z); in the 16O DN2LOGO394 and EM2.2/2.0 runs rc came 12 to 13 minutes after the density file, so 06:00Z is too early.

## Cycle 20, 2026-12-21T07:07Z

1. **d12o resubmitted without the dependency (63590321, same script, limit 3.25 h); 63537295 cancelled.** Reason: runs/Q1/hard12cpu/O16_NNLOsat_B0_ebig12_edens12 has rc 0 since 07:16Z, and its partner in the job runs about a day longer (director, Q2 item 2; PLAN item 4).
2. **The density is accepted for use before the runs.** Same EHF as the run that wrote the HO->HF transform (-41.5565722 MeV), trace 15.99999997 (the reader's limit is 1e-6), and the HF phases agree with that run's MP2 density: 42 blocks with off-diagonal elements, no orbital sign change needed, lowest overlap 0.960 (e_big 10 control, whose runs are in use: 34 blocks, 0.960). New tool tools/phase.py. tools/cmp_obdm.py is not enough here: it compares element by element, and the two densities differ physically.
3. **d12ca stays as it is.** Its dependency is a job with one run, so nothing is gained by a resubmission. Q1 expects that density on 12-22 between 01Z and 05Z, close to its job limit (05:34Z).
4. **No worker cards, no checker, no other jobs.** Reason: there is no new result yet; director's directive Q2 item 1.

## Cycle 21, 2026-12-21T08:07Z

1. **Nothing evaluated as a finding, no worker cards, no checker.** Reason: the call came from the cancelled job 63537295, which cycle 20 replaced by 63590321; that job is 32 minutes into its run and has 2 of 12 runs finished (p12n/nnlosat_o16_B4 and B5_eb12_ed12_es8). T needs the 12 -> 12 runs.
2. **No new compute jobs.** Reason: director's directive Q2 item 1.
3. **NEXT stays `jobs`:** the end of 63590321 starts the next cycle.

## Cycle 22, 2026-12-21T10:07Z

1. **d12o used** (12 runs rc 0, tools/conv.py 0 flagged, density read with 0 skipped, trace 16.0000000). One finding (F-Q2-018) and one checker, because it changes the first sentence of ANSWER (range of the hybrid gain, e_big 12).
2. **F-Q2-018 not confirmed in its first wording.** All table numbers were reproduced; one growth range was wrong (43 to 59%, not 32 to 59%), and two consequences were too strong (e_dens = e_big needed in general; nothing to gain at e_small 10). Corrections applied, not rechecked (director, all threads, item 4).
3. **NNLOsat 12 -> 10 is listed as a formal pass of the charter criterion**, with the note that B2 passes as well and that it fails against e 14. Reason: leaving it out would make the table incomplete; the density does not cause it.
4. **No new compute jobs, no task cards.** Reason: director's directive Q2 (only d12ca is left); the extraction runs in seconds. An unsplit 16O run at e_big 12 would be the next test; the verdict does not need it.
5. **NEXT = jobs.** d12ca ends at the latest about 4 h after it starts, before the closing time 12-22T18Z if the queue wait is short.

## Cycle 23, 2026-12-21T20:07Z

1. **Nothing evaluated, no cards, no checker, no new jobs.** Reason: no Q2 job finished since cycle 22; d12ca (63537296) is pending on Q1's 63517552, and the director limits Q2 to this job.
2. **The queue holds less than 48 h of work, on purpose.** Reason: the thread closes by 2026-12-22T18Z (director, Q2 item 2).
3. **d12ca stays as submitted (8 runs at a time, limit 4 h).** Measured: the 40Ca NNLOsat runs at e_big 12 with e_dens 10 took 2:19 to 2:26 h (12 -> 12), 57 to 58 min (-> 10), 38 min (-> 8), 35 min (-> 6), and at most 61 GB each. Derived: about 2.5 h for the 12 runs.
4. **NEXT = jobs.** If the driver calls after 8 hours (about 04Z) and d12ca has not finished, close at once with `jobs` again.

## Cycle 24 (2026-12-22T05:07Z)

1. **Q1's 40Ca NNLOsat density is accepted.** Measured: runs/Q1/hard12cpuCa/Ca40_NNLOsat_B0_ebig12_edens12/rc is 0 (OBDM written 12-22T03:10Z); `tools/phase.py` against runs/Q1/mp2e12/Ca40_NNLOsat_MP2_e12 MP2 OBDM gives 42 blocks, not_identity=0, lowest identity overlap 0.9537 (16O at e_big 12: 0.960), 15 single elements above 1e-4 with opposite sign, which the two densities can differ by physically. No orbital sign change needed. d12ca.sh checks the trace itself at run time.
2. **d12ca (63537296) stays as submitted.** At 05:10Z it is PENDING with no reason (dependency met), so it starts with the next free node. Derived: about 2.5 h run time, end roughly 08Z to 10Z if the queue is short; this is before the closing time 12-22T18Z.
3. **No task cards, no checker, no new jobs.** Reason: nothing finished; the director limits Q2 to d12ca. One cycle of the day used (cap 6).
4. **NEXT = jobs.**

## Cycle 25 (2026-12-22T08:07Z)

1. **d12ca read, F-Q2-019 written and checked.** All 12 runs rc 0, converged. The prediction from e_big 10 held. The checker confirmed every number; it rejected my first claim "charter criterion not met": B5 at 40Ca 12 -> 10 has ratios 0.66, 0.47, a formal pass by the rule of ANSWER.md (as for 16O in F-Q2-018). Corrected in the finding and in ANSWER ("never in calcium" removed); the pass is labelled offset-driven (B2 0.725, 0.447; B5 only 205 keV closer to B0 than B2).
2. **No task cards and no workers this cycle.** Reason: the only work was collecting one finished set with the thread's existing tools (trunc.py, ratios.py, edens.py, conv.py, final_table.py) and writing one finding; a worker would add only handoff.
3. **No new jobs.** Reason: the charter's done criteria (table B1, B2, B4, B5 at e_small 6, 8, 10 for 16O and 40Ca, and a verdict) are met at hour 115, before hour 132; the director limits Q2 to d12ca and asks for closing by 12-22T18Z. Open items (NNLOsat at e_big 12 without splitting, 48Ca 12 -> 10 without splitting, unsplit densities) stay listed in ANSWER as not done.
4. **Products:** data/final_table.md and ANSWER.md copied to products/Q2/.
5. **NEXT = done.**

## Cycle 26 (2026-12-23T10:07Z)

1. **No action: daily check only.** Reason: DIRECTIVES.md item 6 says a done thread acts only on a (cycle 9) item under its own heading, and the Q2 item says "Done. No action." The steering adds nothing for Q2, and no Q2 job finished (nat.py jobs: none pending or running).
2. **No cards, no workers, no checker, no jobs.** ANSWER.md stays final.
3. **NEXT = done.**

## Cycle 27 (2026-12-24T11:07Z)

1. **No action: daily check only.** Reason: DIRECTIVES.md was updated at 12-24T04:10Z (cycle 12), but the new items are for other threads; under the Q2 heading there is still only "(cycle 9) Done. No action." The steering has no Q2 item, and no Q2 job finished or is queued.
2. **No cards, no workers, no checker, no jobs.** ANSWER.md stays final.
3. **NEXT = done.**

## Cycle 28 (2026-12-25T12:07Z)

1. **No action: daily check only.** Reason: DIRECTIVES.md was updated at 12-24T18:08Z (cycle 13) with "no new directive; all threads closed"; under the Q2 heading there is still only "(cycle 9) Done. No action." The steering has no Q2 item, and no Q2 job finished or is queued.
2. **No cards, no workers, no checker, no jobs.** ANSWER.md stays final.
3. **NEXT = done.**

## Cycle 29 (2026-12-26T13:07Z)

1. **No action: daily check only.** Reason: DIRECTIVES.md unchanged since 12-24T18:08Z; under the Q2 heading only "(cycle 9) Done. No action." The steering has no Q2 item, no Q2 job finished or is queued, and the run is past the compute freeze (hour 216 > 204).
2. **No cards, no workers, no checker, no jobs.** ANSWER.md stays final.
3. **NEXT = done.**
