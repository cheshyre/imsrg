# Decisions of thread Q1

## Cycle 1, 2026-12-17T12:45Z

1. **Two-body file: `emax18_e2max36`** (as INPUTS.md prescribes), although the prep costs used `emax16_e2max32`. Reason: INPUTS.md names it; G0 measures the extra read time and memory.
2. **e_big = 14 for B1/B2 densities at e_dens = 8 and 10.** Reason: measured NAT14->8 + density at 62 min, 77 GB (cpu-4x32); one e_big for both e_dens keeps the comparison clean; 16 costs 1.5x more setup.
3. **G0 = two identical runs each of B0 (HF, emax 6) and B1 (NAT 12 -> 6) for 16O, all with `compute_obdm=true`**, so the same runs also give T1-T3 at e = 6. T1-T3 at e = 8 come from the e_dens = 8 product runs.
4. **Submit the e_dens = 8 product densities (16O, 40Ca, 48Ca; B0 on GPU, B2 on CPU, plus B1 16O) now, in parallel with G0, not after it.** Reason: the same workloads (HF8d, NAT14-8d) passed in the prep with both builds; cost is small (about 0.4 GPU + 2.75 CPU node-hours); keeps compute busy. If G0 or T1-T3 fail, these runs are not published as products.
5. **Fill slots:** 4th GPU slot = 16O B0 at emax 6 with the gpu build (GPU-vs-CPU digits against G0); 4th CPU slot = 16O B1 14 -> 8 (MP2-NAT basis without HF reference, needed to compare B1 and B2).
6. **e_dens = 10 and e_dens = 12 are submitted after G0 passes (next cycle, expected within ~2 h)**, not now. Reason: e12 costs up to 48 node-hours per job; not worth risking on an unchecked input. Heavier nucleus for e12: 40Ca (closed shell, no extra open-neutron structure), layout to be chosen next cycle (cpu-2x64 likely, 48:00:00).
7. **ME inventory HF energies with `method=HF basis=HF emax=8`**, 10 runs in one cpu-16x8 node; precision from the file size.
8. Run-set files live in `runsets/`; worker results as `tasks/<id>.RESULT.md`.

## Cycle 1, later (2026-12-17T13:05Z)

9. **All five 3N files are single precision** (51,715,949,000 bytes each, measured by `ls -l`, task Q1-1-A); the HF energy check is pending (job 63357404). The ME_INVENTORY.md line for an interaction is not final until its NN+3N vs NN-only HF difference is sensible.
10. **Build check for G0:** the baseline has no `CHECK` file (Q1-1-B). I accept the prep report's statement (`experiment/prep/e8/REPORT.md` line 4: both builds pass the build check) as the build-check part of G0; marked "from prep report, not re-verified in this study".
11. **e_dens 10 and 12 submitted now with `--after 63357414` (the G0 job)**, not next cycle, so ~48 h of work is queued (rule "keep 48 h queued"). If G0 or T1-T3 fail, the next cycle (triggered by G0's end) cancels d10 (63357524) and d12 (63357525) with `nat.py cancel`. d10: cpu-8x16, 6 runs (B0 e10 and B2 14->10 for 16O, 40Ca, 48Ca), 18:00:00 (estimate: 16O density e10 4.7 h at 16 threads, heavier nuclei ~2x, plus NAT setup, x1.5). d12: cpu-2x64, 16O and 40Ca B0 at emax 12, 48:00:00 (16O estimate 22-33 h at 32 threads; 40Ca may exceed 48 h: then it is recorded as not finished, and 16O alone is the e12 point).
12. **MP2 occupations are not written by the code** (Q1-1-D: `src/HFMBPT.cc` `GetNaturalOrbitals` line 30 does not print them; `PrintOccupation` line 582 is never called). The MP2 side of the comparison waits for D1's MP2 density product, as the charter says. No code change in Q1.
13. **Hardness series and DN2LOGO394 densities wait for the inventory HF energies** (next cycle).

## Cycle 2, 2026-12-17T13:20Z

14. **ME_INVENTORY.md is final.** HF energies (16O, emax 8) in `data/inventory_HF.csv`, runs `runs/Q1/inventory/inv_*` (all rc 0). 3N shift +54 to +77 MeV for all five interactions: sensible (repulsive, tens of MeV). EM1820 NN+3N EHF -90.2587934 here vs -90.2587733 in the prep run with the emax16 2-body file (2e-5 MeV, derived; expected from the different file).
15. **Hardness series submitted now with `--after 63357414` (G0 job)**, B0 on GPU and B2 (14 -> 8) on CPU, for 16O and also 40Ca for all four interactions (charter requires 40Ca only for DN2LOGO394). Reason: filling the 4-slot layouts costs nothing extra in node count, and 40Ca gives the A-dependence of the hardness effect. Cost 0.75 GPU + 5.5 CPU node-hours (booked).
16. **G0 status at 13:15Z:** B0 pair (g0_O16_B0_e6_a/b) identical E_core -125.298604, T1-T3 pass; GPU run gpuchk identical to CPU. B1 pair still running; evaluated by task Q1-2-B.
17. **Level 2 comparison basis:** the MP2 and IMSRG(2) densities must be compared in the same single-particle basis; task Q1-2-C determines in which basis `_OBDM.dat` is written. Working plan: compare in the HF basis at e_dens (B0 IMSRG(2) density vs MP2 density at the same emax), where no basis transformation is needed.
18. **F-Q1-001 corrected after the checker did not confirm it** ('bit-for-bit' false: OBDM differs ≤2.1e-15, B1 flow last digit). G0 itself passes (criterion 1e-6 MeV). Finding stays 'likely' until a re-check next cycle; d10/d12/hard8 proceed since the gate criterion holds. Build check now cited from the prep check logs (baseline); GPU build check not verified — GPU B0 products are accepted on the GPU-vs-CPU agreement (1e-15) instead.
19. **F-Q1-001 established** after re-check. GPU products at e8 need their own T1-T3 (checker caveat); no extra CPU comparison run submitted, because B0 e8 CPU vs GPU is covered by T3 and the e6 agreement.

## Cycle 3, 2026-12-17T14:15Z

20. **MP2 densities submitted now with D1's build e0f6d48** (task Q1-3-C), not after D1's products/BUILD file. Reason: a second agent checked the writer at 16O 8 -> 6 (F-D1-001), and the build passes the build check. Our runs use emax = emax_imsrg = 8 (no truncation, HF basis), the setting closest to the checked case. Cost is about 1 cpu node-hour. If D1's 14->8 check later fails for a reason that touches the writer, the mp2e8 runs are redone.
21. **The MP2-vs-IMSRG(2) comparison at e8 uses B0 (HF basis, emax 8) on the IMSRG side** and the MP2 density in the HF basis at emax 8, with the same 2-body file and inputs. Both HF solutions come from the same calculation, so the orbit-by-orbit comparison is valid if the HF energies agree (checked when comparing).
22. **The first IMSRG-side analysis (Q1-3-D) uses the occupation eigenvalues**, which need no common basis: B0, B1, and B2 at 16O e8, and B0 over five interactions.
23. **F-Q1-002 and F-Q1-003 established** after checks. F-Q1-003 was narrowed as the checker asked: the B0-vs-B1/B2 offset is reported for EM1.8/2.0 only, without attributing it to the basis (e_big and build also differ); the hw/e8 convergence caveat was added. Separating basis from e_big is parked (PARKED.md), because it does not bear on MP2-vs-IMSRG(2).
24. **NEXT = jobs.** The mp2e8 job (~1 h) triggers the next cycle; 48 h of work stays queued (d12 48 h, d10 18 h).

## Cycle 4, 2026-12-17T15:10Z

25. **All four finished jobs are complete (rc 0 for all 11 mp2e8 runs, d8cpu, hard8gpu_Ca40, hard8cpu_O16).** Five task cards: A, B publish the 14 remaining e8 densities; C checks the MP2 densities and tabulates occupation differences (H1, H2); D computes block distances and subspace angles at e_small 4, 6 (first H4 data); E submits MP2 at e10/e12.
26. **Phase check in the comparison (D):** the MP2 and B0 runs come from different builds, so HF orbit signs may differ; D reports results with and without sign alignment. Eigenvalue-based numbers (C) are phase-independent.
27. **MP2 at e10 and e12 run with emax_imsrg = 6**, because the writer outputs the MP2 density in the HF basis of the full emax space before the truncation (Q1-3-C); a small emax_imsrg keeps the flow cheap. The file dimension is checked when the runs return. 16O at e12 pairs with the d12 B0 run for e_small 10 angles (H4).
28. **Parked B2 e_big 8 -> 8 run not submitted:** it would need the baseline build, and the only bundle this cycle uses D1's build.

## Cycle 6, 2026-12-17T21:10Z (cycle 5 never ran: api 429)

29. **Cycle 4 results A, C, D, E taken into the records as they stand;** Q1-4-B (40Ca hardness products) was never run and is reissued as Q1-6-A with all 8 runs (Ca40 NNLOsat B2 has finished).
30. **F-Q1-004 written** from Q1-4-C (MP2 negative eigenvalues 5/11 vs IMSRG(2) 0/11; MP2/IMSRG(2) depletion ratio rises with hardness) and sent to a checker first (directive Q1.2).
31. **Subspace angles of Q1-4-D are not a finding** (directive Q1.3): builds differ and the sign alignment failed. B0 e8 is rerun with the MP2 build e0f6d48 (set b0e8sb, 11 runs, cpu-16x8, ≤4 node-h); D1's build e0f6d48 has no GPU variant, so this one set stays on CPU.
32. **Hardness series at e_dens 10 on GPU** (directive Q1.4): 6 B0 runs on gpu-shared-1x16 (only layout with ≥28 GB per run), 12 h limit because GPU e10 time is not measured; the 16O EM1820 run validates against the CPU d10 run. Its MP2 partners at e10 (8 runs, CPU, D1 build). Reason: charter asks for space dependence of the hardness trend; GPU hours are almost unused.
33. **d10 16O (B0, B2) published now; 40Ca/48Ca d10 and d12 are still running.** Directive Q1.6: if they crash (rc 139/134) they are not resubmitted.
34. **F-Q1-004 established after a revision:** the first check rejected "MP2 deficit closes with hardness" (40Ca ratio crosses 1); the claim now reads "ratio rises with hardness" and is limited to emax 8, hw 16. The trend stays likely until hard10gpu/mp2e10h return.
35. **F-Q1-005 written** from Q1-6-C (16O EM1820 ratio stable e8 -> e10; MP2 negatives appear at e10/e12); sent to a checker this cycle.
36. **No more jobs this cycle.** Queued work: d12 (48 h job, running), d10 40Ca/48Ca, b0e8sb, hard10gpu (6 GPU jobs), mp2e10h. NEXT = jobs; b0e8sb (~2-3 h) is the next trigger, for same-build subspace angles.
37. **F-Q1-005 established** after the checker confirmed every number; settings text corrected (emax_imsrg 8 at e8, build of the e8 B0 run gpu2, counts are p+n), noise argument replaced by the checker's evidence.

## Cycle 7, 2026-12-18T00:07Z

38. **d10 finished with rc 0 for all 6 runs** (no crash, directive Q1.6 does not apply); 5 of 6 hard10gpu runs rc 0, Ca40 DN2LOGO394 still running. Three task cards: A publishes 40Ca/48Ca e10 (completes done criterion 1 once B2 passes), B publishes the 16O hardness e10 densities and checks GPU vs CPU at e10, C compares MP2/IMSRG(2) at e10 for 40Ca/48Ca and tabulates the IMSRG(2) hardness at e10.
39. **The GPU 16O EM1820 e10 run is not published:** the CPU run of the same name is already the product; the GPU run serves as the GPU-vs-CPU check.
40. **No new jobs this cycle.** Queued: d12 (running, to ~hour 50), b0e8sb (pending, 11 runs), mp2e10h (pending), Ca40 DN2LOGO394 e10 GPU (running). A same-build B0 e10 set for e_small 10 angles is decided after b0e8sb shows whether the build difference matters for the OBDM at all (if b0e8sb and the baseline/gpu B0 e8 densities agree to ~1e-10, existing e10 densities can be used directly).
41. **F-Q1-006 established** after the checker confirmed every number from raw OBDM files; added: emax_imsrg 6 vs 8 of the MP2 runs, 16O row, e3max 24 caveat, GPU=CPU measured for 16O only, two-point limit. Done criterion 1 is met: B2 densities at e_dens 8 and 10 exist and pass T1-T3 for 16O, 40Ca, 48Ca (products, Q1-6-B, Q1-7-A).
42. **Q1-7-C's "rc 38" for Ca40 DN2LOGO394 e10 is wrong:** the run has no rc file and job 63382161 is RUNNING (nat.py jobs, 00:4xZ), in the OBDM step. It is collected when it ends.

## Cycle 8, 2026-12-18T01:15Z

43. **The sign question is tested directly (Q1-8-B):** per block (dim <= 6) all sign vectors are tried; if identity minimises ||MP2 - S G S|| everywhere, the HF phases of the two builds agree. The b0e8sb runs then confirm it by element-wise comparison with the old B0 densities. Reason: this decides whether the existing e10 densities can be used for angles without new runs.
44. **The subspace comparison gets a second measure besides angles: occupation loss** (IMSRG(2) occupation that the MP2-selected subspace misses relative to the optimal one, with the plain HF truncation as reference). Reason: an angle between orbits with nearly equal tiny occupations is large but harmless; the loss says whether the truncation keeps the wrong subspace.
45. **16O e8 pairs at hw 12, 20 (NNLOsat 12, 14) submitted (Q1-8-C),** because all files have arrived with single-precision size and INPUTS.md assigns the hw dependence of the MP2-IMSRG gap to Q1 for 16O. Cost about 1.1 gpu + 1.5 cpu node-hours. The 3N check is the file size plus a sensible HF energy.
46. **F-Q1-007 written as 'likely'** from Q1-8-B and a per-block look at the discarded MP2 orbit (`tools/neg_direction.py`). It is checked now, and raised to established only if b0e8sb reproduces the published B0 e8 densities element by element (directive Q1.3).
47. **F-Q1-007 rewritten after the check did not confirm it.** Numbers stand (31 rows reproduced). Withdrawn: "negative occupations are the failure mode". Reason: a perfect choice of the dropped orbit still leaves 65% (16O) and 97% (40Ca) of the NNLOsat loss, and in 40Ca d3/2 the negative orbit is the best one to drop. The particle-hole part of the MP2 density is recorded as a possible cause, open.
48. **40Ca B0 e10 for EM2020, EM2220, NNLOsat submitted on GPU** (hard10gpuCa, 3 jobs, 3.0 gpu node-hours booked, 4 h limit from the measured 2.5 h of 40Ca DN2LOGO394). Reason: the MP2 partners exist (mp2e10h), and 40Ca NNLOsat has the largest loss in F-Q1-007, so its space dependence is needed.
49. **F-Q1-008 written** from Q1-8-D (hard interactions at e10) and checked in this cycle together with the revised text of F-Q1-007.
50. **MP2 densities at emax 12 submitted** (mp2e12, 63392030, 1 cpu node-hour): 40Ca EM1820 as the partner of d12, and 16O EM2220, 16O NNLOsat, 40Ca NNLOsat to see whether the negative MP2 occupations keep growing with emax. Reason: the node has 4 slots, and the growth from emax 8 to 10 (F-Q1-008) is a two-point statement.
51. **F-Q1-007 and F-Q1-008 corrected after the second check.** The first wording of F-Q1-008 missed that its NNLOsat result depends on the code's signed ordering; `tools/loss_by_order.py` reproduces the checker's numbers. Both stay 'likely' until b0e8sb is compared.
52. **Q1-8-E is not dispatched in this cycle,** because no b0e8sb run has finished. NEXT = jobs, so the end of b0e8sb, hw8gpu, or mp2e12 starts the next cycle; its first task is Q1-8-E.

## Cycle 9, 2026-12-18T02:10Z

53. **Q1-8-E is reissued as Q1-9-B for the five 16O runs of b0e8sb that have finished;** the six Ca runs are still in the density step. Reason: the 16O half of the sign test needs no further waiting. Q1-9-A checks and publishes the ten hw8gpu densities.
54. **Three IMSRG(2) densities at emax 12 submitted on GPU** (hard12gpu: 16O EM2220, 16O NNLOsat, 40Ca NNLOsat; jobs 63393852 to 63393854; 36 h limit; 27 gpu node-hours booked). Reason: the charter asks for e_small 10, which needs a density at emax 12, and F-Q1-008 rests on two emax points. The MP2 partners are in mp2e12. Nuclei stay within the charter (16O and one heavier nucleus).
    Risks: the wall time is an estimate (about 12 h for 16O, derived from 1.7 h at emax 10; not measured), and the memory is close to the slot (57 GiB measured for the MP2 run at emax 12, 64 GB in the slot). If a run is killed for memory, it is not resubmitted on this layout.
55. **Steering of 2026-12-17 (perturbative triples):** no Q1 run, finding, or plan item uses them. Nothing to change.
56. **F-Q1-009 reworded after the check did not confirm the first wording.** All table numbers were reproduced; the bound (1.3%, not 1.1%) and the range for NNLOsat were wrong, and the stability holds for the summed occupation only. It stays 'likely'.
57. **The particle occupations in Q1-9-A.RESULT.md are wrong** and are replaced by `tools/particle_occ.py`, which reproduces F-Q1-003 at hw 16. The published densities are not affected.
58. **F-Q1-007 is established without waiting for the Ca runs of b0e8sb** (changes decision 46). Reason: its checker compared the HF coefficients of both members in all 17 pairs (16O and Ca, emax 8 and 10) and found no sign change. This tests the pairs themselves, while b0e8sb compares IMSRG(2) with IMSRG(2). Q1-10-A stays as a cheap record.
59. **F-Q1-008 sent to a checker for its wording.** Its open point was the same sign question.
60. **F-Q1-008 reworded after its second check.** The numbers were reproduced again; the title now limits the effect of the ordering to e_small 6 and 8, and the sentence "growth is not specific to MP2" is withdrawn for NNLOsat and EM2220. It stays 'likely': the new text is unchecked, and the 40Ca partners at emax 10 are still running. No further check until those numbers are added.
61. **The number of pairs is 19, not 17** (item 58, F-Q1-007): 11 at emax 8 and 8 at emax 10. The second checker compared the HF coefficients of all 19: largest difference 5.0e-7, no sign change.
62. **NEXT = jobs.** The cycle ends early because all remaining steps need finished runs. Queued work covers more than 48 h (d12, hard12gpu).

## Cycle 10, 2026-12-18T03:10Z

63. **The sign and build question is closed for all 11 emax 8 pairs** (Q1-10-A; the lead repeated the element comparison on the raw files of the six Ca pairs). F-Q1-007 keeps its status; only its same-build paragraph is completed. No checker was used, because no claim changed.
64. **The cards for the next three job sets are written now** (Q1-11-A, B, C; Q1-10-B from cycle 9), so that the next cycle can dispatch at once.
65. **No new jobs.** d12 and hard12gpu cover the next 48 h, and the runs the charter still needs are all queued or running.
66. **The cycle ends early, NEXT = jobs.** Nothing else on the main line can be done without a finished run.

## Cycle 12, 2026-12-18T08:07Z

67. **The cards Q1-11-A and Q1-11-B are completed for 40Ca NNLOsat by two new cards** (Q1-12-A, Q1-12-B). Reason: the old cards have results for the other two runs, and finished work is not repeated.
68. **F-Q1-008 corrected: ordering by absolute occupation is not always at least as good.** In 40Ca EM2220 at emax 10, e_small 8 it raises the loss from 3.25e-3 to 3.44e-3. The old sentence ("did not raise the total loss in any case") was true for the 46 rows of cycle 8 only. The finding goes to a checker in this cycle.
69. **The 16O member of d12 is used before its job ends** (Q1-12-C, Q1-12-D). Reason: it has rc 0 since 07:29Z, its MP2 partner exists (mp2e10/O16_EM1820_MP2_e12), and it gives the first value at e_small 10.
70. **Steering of 2026-12-17 (perturbative triples):** still no Q1 run, finding, or plan item uses them.
71. **The claim that the code drops orbits with negative MP2 occupation first is withdrawn** (made in cycle 8, in F-Q1-007, F-Q1-008, ANSWER, and STATUS; also in decisions 51, 60, 67, 68 and in the RESULT files of Q1-8-D, Q1-11-B, Q1-12-B, Q1-12-D, which stay as they are). Reason: `GetNaturalOrbitals` re-sorts by |occupation|; found by the checker of F-Q1-010, confirmed by the lead in the source and in three run logs. How it was missed: the order was assumed from the analysis script and never compared with the code or the logs, and two earlier checks tested the arithmetic, not the premise.
72. **F-Q1-007 goes back from established to likely** until its corrected text is checked, because its title number changed (16O 1.45e-2 -> 9.48e-3).
73. **Q2 is told through STATUS.md and ANSWER.md** that its parked item on `NAT_order` rests on the withdrawn claim.
74. **F-Q1-007, F-Q1-008, and F-Q1-010 are established** (changes decision 72). Reason: an independent check recomputed all 59 rows from the raw files, confirmed the code's order in all 23 MP2 runs, and confirmed the title claims. Its text corrections are applied; they were not checked a further time.
75. **NEXT = jobs, no new submissions.** The remaining runs (d12 40Ca, mp2hw8, mp2e12, hard12gpu) are in the queue and cover 48 h. The cycle ends early because the rest of the main line needs them.

## Cycle 13, 2026-12-19T00:07Z

76. **`OMP_STACKSIZE=1G` written into the three `job_00N.inner.sh` files of hard12gpu** (director's directive Q1.1). All three jobs were pending, and each file differs from the old one by this setting only.
77. **Gap queue: five more IMSRG(2) densities at emax 12 on GPU (hard12gpu2: 16O EM2020, DN2LOGO394; 40Ca EM2020, EM2220, DN2LOGO394) and their MP2 partners (mp2e12h) submitted.** Reason: Matthias's steering of 2026-12-18 asks Q1 to queue the e12 densities and the remaining hardness rows needed at e_small 10. It overrides the director's "no new run sets" (Q1.4). Booked 45 gpu and 1.25 cpu node-hours. The nuclei stay within the charter (16O and one heavier nucleus); 48Ca at emax 12 is not run.
78. **No same-build pairs are queued.** The steering names them, but the question is closed: a same-build repeat of all 11 emax 8 densities gives the same matrix elements to 1e-14 (decision 63), and the HF orbits agree in all pairs.
79. **Risk of the GPU sets:** peak memory at emax 12 is 57 GiB (60.0e6 kB, measured on CPU in d12) in a 64 GB slot, and the GPU wall time at emax 12 is not measured. If the first job is killed for memory, the rest will be too; then cancel them and use CPU nodes (cpu-2x64, measured 18 h for 16O and 34 h for 40Ca).
80. **The old cards Q1-10-B and Q1-11-C carry a note** not to rewrite the shared loss tables, because Q1-13-B appends to them at the same time.
81. **F-Q1-011 (40Ca at emax 12) and F-Q1-012 (angles) are written, and F-Q1-009 gets its MP2 side;** two checkers verify them in this cycle. Reason: these three carry the final ANSWER.
82. **The proton and neutron labels in Q1-10-B were swapped;** the CSV header, the script, and a note in the RESULT file are corrected. Found by comparing with `data/mp2_vs_imsrg_occ_e8.csv` (tz-1 is the proton).
83. **The cards Q1-14-A and Q1-14-B are written now,** so that the first cycle after the gap can dispatch at once.
84. **F-Q1-009 stays 'likely' and is reworded after its check** (numbers confirmed, first wording not): the order of the interactions is claimed for the occupation only, DN2LOGO394 is named as the exception, and the p1/2 share of the NNLOsat loss is added. No further check, because only the wording narrowed (directive: checkers only for verdicts).
85. **F-Q1-011 is established** (all numbers confirmed; one digit and two wording points corrected).
86. **F-Q1-012 stays 'likely' and is reworded after its check:** the title's rule for e_small = emax - 2 and the statement on the median angle were wrong; the effect of the orbit order and the EM1820 shares are added. It is checked again as part of the final ANSWER, when the emax 12 rows of the hard interactions are in it.
87. **NEXT = jobs.** Everything left needs the emax 12 runs of the gap queue.

## Cycle 15, 2026-12-20T05:07Z

88. **The eight emax 12 densities are rerun on CPU** (steering of 2026-12-20), in the new sets hard12cpu, hard12cpuO, hard12cpuCa; the failed directories stay as they are. All eight GPU runs ended with rc 137 after 45 to 65 s while reading the 3N file, at 56 GB.
89. **40Ca NNLOsat and 16O EM2020 run alone on cpu-1x128, the other six in pairs on cpu-2x64.** Reason: 40Ca NNLOsat would need 44 to 45 h on 64 threads, too close to the 48 h limit. Derived from its number of commutators at emax 10 (22290), the growth from emax 10 to 12 in EM1820 (1.50, or about 1.54 from its faster growth at emax 8 to 10), and 4.71 s per commutator in d12. The other 40Ca runs come out at 37 to 39 h. That 128 threads are faster than 64 at emax 12 is assumed, not measured. 16O EM2020 is the run left over from the pairs. Expected use is about 160 of the 224 booked node-hours (derived).
90. **OMP_STACKSIZE=1G was exported before submission;** `nat.py` hands its environment to sbatch. The job scripts do not contain it, and that it arrives in the jobs is not verified. d12 ran without it at emax 12.
91. **The closing limit moves from hour 96 to hour 168.** Reason: the steering asks for the reruns, and they need 20 to 40 h after their start.
92. **The five new rows of negative MP2 occupations go into F-Q1-011 marked as not checked.** They extend the trend and change no claim; they are checked with the final ANSWER.
93. **Cycle 14 left no record;** nothing of it was found to repair (clean checkout, no commit).
94. **NEXT = jobs.** Everything left needs the emax 12 densities.

## Cycle 16, 2026-12-20T14:07Z

95. **The closing limit is hour 120 (2026-12-22T13Z), not hour 168** (changes decision 91). Reason: the director's directive Q1.3. It does not conflict with the steering: the last run is expected at 12-21T22Z, and the job limits end at 12-22T05:34Z at the latest.
96. **NEXT is a fixed time, 2026-12-21T03:30Z, instead of `jobs`.** Reason: 16O NNLOsat shares a job with 40Ca EM2220, so its job ends about 15 h after the run itself. A finished job still starts a cycle earlier (`cmd_pulse` in nat.py).
97. **Expected ends (derived, not measured):** measured flow time plus the density time of the EM1820 run of the same nucleus in d12, scaled by the number of Magnus operators (16O 12, 12, 12, 13 against 11; 40Ca 17, 17, 18, 19 against 16). For the two runs on 128 threads this assumes the speed of 64 threads.
98. **No workers, no new jobs in this cycle.** No run has finished, and the director asks for no other submissions.

## Cycle 17, 2026-12-21T04:07Z

99. **The cards Q1-14-A and Q1-14-B are replaced** by one pair of cards per group of finished runs (Q1-17-A, B for 16O EM2020, EM2220, DN2LOGO394; Q1-17-C, D for 16O NNLOsat). Reason: they had collected two override notes each, and the runs end at different times.
100. **F-Q1-013 is written as 'likely' and not sent to a checker yet.** Reason: it gets one check, when the 16O NNLOsat row is in; NNLOsat carries the verdict.
101. **Expected end of 16O NNLOsat (derived): between 04:09Z and 05:34Z.** From the density time per Magnus operator of 16O DN2LOGO394 and EM2220 (6121 and 6512 s, 12 operators each) times 13, plus its flow time of 2708 s. NEXT is a fixed time because its job ends only with 40Ca EM2220.

## Cycle 18, 2026-12-21T06:07Z

102. **New expected ends (derived), replacing 97 and 101.** Scaled by the number of commutators of the same case at emax 10 (N_Commutators in `runs/Q1/hard10gpu*`), not by the number of Magnus operators. 16O took 6.50 (EM1820), 6.62 (DN2LOGO394), 6.91 (EM2020), and 6.94 (EM2220) s at emax 12 per commutator at emax 10. With 13231 commutators and 6.94 s, 16O NNLOsat ends at 06:49Z. For 40Ca the range is 7.07 s (decision 89) to 7.55 s (scaled by EM2220 over EM1820 in 16O).
103. **128 threads bring no visible gain at emax 12:** 16O EM2020 on cpu-1x128 took 6.91 s per commutator, EM2220 on 64 threads 6.94 s. So 40Ca NNLOsat needs about 44 to 47 h of its 48 h (derived), not less as assumed in 89. If it hits the limit, the study closes without it; a rerun cannot end by hour 120. Its OBDM file is written about 10 to 15 min before the end of the run (seen in the 16O runs), so an OBDM file without rc 0 is looked at before the run is given up.
104. **NEXT = at 2026-12-21T06:55Z,** and no waiting inside this cycle. Reason: the run is expected to end when this cycle may no longer start workers. Its job ends only with 40Ca EM2220, so `jobs` would come about 12 h late.
105. **No workers and no new jobs in this cycle.** No further run has finished, and the director asks for no other submissions (Q1.1).

## Cycle 19, 2026-12-21T07:07Z

106. **The cycle waited 9 minutes for the end of 16O NNLOsat** (rc 0, seen at 07:16Z). Reason: its density file was already written, and Q2 waits for the product.
107. **F-Q1-013 is established after its check.** All numbers were confirmed. The lead's explanation of the ordering penalty (p1/2 p at e_small 4 and 6) was wrong at e_small 6, where it is a near tie in p3/2 p; text corrected, not rechecked.
108. **The gap between EHF (-41.6 MeV) and E_core (-124.4 MeV) in 16O NNLOsat, noted by a worker, is not followed.** Reason: emax 8 and 10 give the same picture (-41.3 / -121.0 and -41.5 / -123.8).
109. **NEXT = jobs.** Each of the four remaining jobs now ends with its 40Ca run, so a finished job is the right signal. No new jobs (directive Q1.1).

## Cycle 20, 2026-12-21T16:07Z

110. **No workers, no new jobs, and no early checks in this cycle.** This is the 8-hour call, not a finished job. All four 40Ca runs are still computing the density (flows ended, out.txt at "504 operator transformations"; no rc file). The cards Q1-18-A and Q1-18-B are ready, 16O is complete, and the final ANSWER is checked once, with the 40Ca rows in it.
111. **NEXT = jobs.** Each job ends with its 40Ca run, and a cut of 63517552 at its limit (12-22T05:34Z) also starts a cycle.

## Cycle 21, 2026-12-21T19:07Z

112. **40Ca EM2020 at emax 12 is written up now as F-Q1-014, 'likely', without a checker.** Reason: as with F-Q1-013, the finding gets one check, when the NNLOsat row is in or the study closes; NNLOsat carries the verdict.
113. **New expected ends (derived), replacing 102 for 40Ca:** EM2020 took 7.04 s from the end of its flow to the end of the run, per commutator at emax 10 (131257 s, 18652). With the same rate: EM2220 19:35Z, DN2LOGO394 20:29Z, NNLOsat 12-22T01:54Z. For NNLOsat this assumes that 128 threads run at the speed of 64, as seen in 16O (decision 103).
114. **Card Q1-18-B gets a step for the best choice of the MP2 orbits.** Reason: the worker did not compute it for EM2020, and in 16O NNLOsat it separates the ordering from the orbitals.
115. **NEXT = jobs, no waiting for EM2220, no new jobs** (directive Q1.1). Reason: each job end starts a cycle.

## Cycle 22, 2026-12-21T20:07Z

116. **40Ca EM2220 at emax 12 is added to F-Q1-014, still 'likely' and without a checker.** Reason: as in decision 112, one check when the NNLOsat row is in or the study closes.
117. **The lead checked the orbit signs of the EM2220 pair before using its loss.** Reason: the worker reported 5 blocks where a sign flip fits better, and a flipped HF orbit would fake a loss. The HF coefficients show no flip (`tools/hf_sign_check.py`), so the numbers stand. The check is now step 5 of card Q1-18-B.
118. **NEXT = jobs, no waiting for DN2LOGO394 (expected 20:29Z, derived in decision 113), no new jobs** (directive Q1.1). Reason: the end of its job starts a cycle. EM2220 ended at 19:32Z against 19:35Z predicted, so the estimates for the other two are kept.

## Cycle 23, 2026-12-22T00:07Z

119. **Cards Q1-18-A and Q1-18-B are dispatched again for 40Ca DN2LOGO394 (63517548, rc 0).** Reason: the cards take whatever finished run has no row yet; NNLOsat (63517552) is still in the density step and is not waited for.
120. **40Ca DN2LOGO394 at emax 12 is added to F-Q1-014, still 'likely' and without a checker** (as decisions 112, 116). Its loss at e_small 8 (2.6e-3) still grows with emax (1.24 times from 10 to 12), like EM2020 and EM2220.
121. **NEXT = jobs, no new jobs** (directive Q1.1). Reason: NNLOsat ends after this cycle (expected about 01:55Z); its end or its cut at 05:34Z starts the next cycle, which publishes it, checks F-Q1-014 once, and closes by 13Z.

## Cycle 24, 2026-12-22T04:07Z

122. **Cards Q1-18-A and Q1-18-B dispatched for 40Ca NNLOsat (63517552, rc 0, wall 165677 s, maxrss 58.8 GB; nat.py runs).** Reason: the last open run of the plan; NNLOsat is published first (directive Q1.1).
123. **F-Q1-014 is established.** The checker confirmed every number from the raw OBDM files with its own code; one ratio corrected (23.7 -> 23.8), the settings line now names all pairs, and the consequence was narrowed: no threshold is defined, and e_small 10 is measured only at emax 12 (emax-2), so its convergence in emax is not claimed.
124. **No emax 14 pair is planned.** Reason: directive Q1.1 (no new runs) and the close by 13Z; an emax 14 IMSRG(2) density would not finish in time. Written as a limit in ANSWER.md.
125. **ANSWER.md is checked as a whole before `done`** (plan step 3). If the check confirms, NEXT = done in this cycle.
126. **ANSWER.md is final.** The checker recomputed every number from the raw OBDM files (95 loss rows, 30 hw rows) and confirmed. Three wording points fixed without a recheck (no number changed): the e_small 8 growth holds for all five interactions, not only the hard ones; the ordering cost at e_small 10 in 16O (1.06 to 1.49 times the best choice) is added; the first sentence says EM1.8/2.0 is close in absolute terms only. The cycle-15 negative-occupation rows are now checked.
127. **NEXT = done.** Both done criteria of the charter are met: B2 densities at e_dens 8 and 10 exist and pass T1/T3 for 16O, 40Ca, 48Ca (F-Q1-002, F-Q1-006), and ANSWER.md gives the differences with numbers by nucleus, space, and hardness. No jobs are queued; cpu 238.7 of 600 node-hours used (nat.py jobs).

## Cycle 25 (2026-12-23T06:07Z)
- No action taken. Reason: no jobs finished or running; director's directive for Q1 (cycle 9) is "Done. No action."; steering of 2026-12-20 (CPU reruns of the emax 12 densities) was carried out in cycles 21 to 24 (last: runs/Q1/hard12cpuCa, rc 0). ANSWER.md stays final; NEXT=done.

## Cycle 26 (2026-12-24T07:07Z)
- No action taken. Reason: no jobs finished or running (nat.py jobs: last job 63517552 COMPLETED; cpu 238.7 of 600); director's directive for Q1 is still "(cycle 9) Done. No action."; steering items unchanged and already carried out. ANSWER.md stays final; NEXT=done.

## Cycle 27 (2026-12-25T08:07Z)
- No action taken. Reason: no jobs finished or running (nat.py jobs: last job 63517552 COMPLETED; cpu 238.7 of 600); director's directive for Q1 is still "(cycle 9) Done. No action."; steering items unchanged and already carried out. ANSWER.md stays final; NEXT=done.
- 2026-12-26 cycle 28: no action taken. Reason: no finished or running jobs, the director's Q1 item says no action, and run hour 212 is past the compute freeze (hour 204). ANSWER.md stays final.
