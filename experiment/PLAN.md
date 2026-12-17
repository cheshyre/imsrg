# Study plan: IMSRG-improved natural orbitals

> Exported from the plan document on December 17, 2026. Where this plan and `experiment/framework/RUNBOOK.md` differ on how the run is driven (cycles, merges, alarms), the runbook describes what was built.

Dec 13, 2026 · @Matthias

Version 5 of the plan. The run starts on Friday, December 18, 2026, on NERSC Perlmutter. The three preparation sessions are finished and merged into `nat-experiment/main`; their measured costs are in Preparation results. The full IMSRG(3) crashed on Perlmutter; the production recipe, IMSRG(3)-N7, never calls the crashing routine and gets its Perlmutter test on December 17. Three decisions are open. The Compute budget section predates the measurements.

## Decisions needed

- [ ] **Share of the Claude usage limits.** The run draws on the same five-hour and weekly limits as your own Claude use and your scheduled tasks. Default: the run paces itself to about 70% of a week's limit and leaves the rest to you. Turning on usage credits would remove the pauses and cost money; default: off.
- [ ] **Interactions.** Only the 1.8/2.0 (EM) files in `/pscratch/sd/h/heinzm/MEs/1820_EM_magic/` are known on Perlmutter. Default: the run uses 1.8/2.0 (EM) only, NN-only and NN+3N. A second interaction needs its file paths.
- [ ] **Density range.** A density at e\_max = 14 is not affordable, and one at e\_max = 12 takes 22 to 33 hours per nucleus. Default: densities at e\_max = 8 and 10 for all nuclei, and at e\_max = 12 for 16O and one heavier nucleus.

**Decided on December 17**

- **Budget.** The run may use the entire remaining allocation of m5410 and m5410\_g. CPU jobs may continue past the CPU allocation at lower priority.
- **IMSRG(3).** The run uses IMSRG(3)-N7: `IMSRG3=true imsrg3_n7=true`, with `imsrg3_mp4=false discard_residual_input3N=true` kept explicit. The parameter analysis is in `experiment/knowledge/imsrg3-n7-recipe.md`.
- **No notifications.** Nothing notifies Matthias during the run.
- **Remote Control.** Every interactive Claude Code session on Perlmutter connects to Remote Control at startup.
- **Plan formats.** Task cards for workers follow the i-have-adhd rules; thread plans and this document do not.

## Before Friday

**Matthias's own list.** These are his tasks, not the run's. The run uses their results where they exist (file paths, timings, a GPU build, queue settings); only the matrix elements are required.

- [x] Copy matrix elements to Perlmutter from JUDAC
- [x] Run a quick performance test on Perlmutter
- [x] Attempt to port the code to GPUs on Perlmutter
- [x] Study the most effective queuing strategies on Perlmutter

**Needed from Matthias for the framework.**

- [x] Claude Code on Perlmutter: version 2.1.347, signed in with the Claude Max account until January 6 to 9, 2027
- [x] GitHub SSH access from Perlmutter
- [ ] Set `remoteControlAtStartup` to `true` in `~/.claude/settings.json` on Perlmutter. Do not create a `claude setup-token` token: Remote Control cannot connect with one.
- [ ] December 17, evening: start the e\_max = 8 session with `experiment/prompts/prep-e8.md`. It also checks the scrontab and the two survival jobs after the maintenance.
- [ ] Optional: delete the merged branches `nat-experiment/prep-cpu`, `nat-experiment/prep-gpu`, and `nat-experiment/prep-queue` on GitHub. All their commits are in `nat-experiment/main`.
- [ ] Before the start: the 2-hour rehearsal of the framework with one command.

The workflow QOS is not available to m5410 and not needed: the cron QOS with scrontab ran a 22-hour driver without a gap.

## Preparation results

Three Claude Code sessions measured CPU performance, a GPU port, and queue behavior on Perlmutter on December 15 and 16, 2026. The full record is [`experiment/prep/SYNTHESIS.md`](https://github.com/cheshyre/imsrg/blob/nat-experiment/main/experiment/prep/SYNTHESIS.md) on `nat-experiment/main`. Numbers are measured with 1.8/2.0 (EM) NN+3N at ħω = 16 MeV unless marked derived or projection.

1. **Pack narrow runs.** IMSRG(2) stops scaling at 16 to 32 threads. Packed runs give 7 to 10 times the results per node-hour of one run per node.
2. **Densities are the main cost at the IMSRG(2) level.** A density at e\_max = 10 takes 4 to 8 hours per nucleus, at e\_max = 12 about 22 to 33 hours (derived), and e\_max = 14 is out of reach.
3. **IMSRG(3) did not run with the realistic input.** It crashes with 2 or more threads, and the truncations did not bound memory. Perturbative triples work and are cheap.
4. **The GPU offload is worth using for densities.** With `IMSRG_USE_GPU=ON` (default off, CPU build unchanged) a density run is 3.4 times faster with identical digits, measured NN-only at e\_max = 8.
5. **The CPU allocation is small.** About 3,300 CPU node-hours and 18,600 GPU node-hours are left.

**Cost per run on a packed CPU node**

| Workload | Runs per node × threads | Wall time per run | Memory per run | Node-hours per run |
| --- | --- | --- | --- | --- |
| IMSRG(2), e\_max = 8 | 16 × 8 | 7 min | 8 GB | 0.008 |
| IMSRG(2), e\_max = 10 | 16 × 8 | 42 min | 28 GB | 0.044 |
| IMSRG(2), e\_max = 12 | 8 × 16 | 1.6 h | 57 GB | 0.20 |
| IMSRG(2), e\_max = 14 | 4 × 32 (derived) | 4.3 h at 128 threads | 119 to 144 GB | 1.1 to 1.5 (derived) |
| NAT 14 → 10 with IMSRG(2) | 4 × 32 | 54 min | 85 GB | 0.22 |
| Density, 16O, e\_max = 8 | 8 × 16 | 28 min | 8 GB | 0.06 |
| Density, 16O, e\_max = 10 | 8 × 16 | 4.7 h | 28 GB | 0.58 |
| Density, 48Ca, e\_max = 10 | 1 × 128 | 8.0 h | 28 GB | 1.2 packed (derived) |
| Density, 16O, e\_max = 12 | 4 × 32 or 8 × 16 (estimate) | 22 to 33 h (derived) | 57 to 63 GB | 3 to 8 (derived) |

The recommended CPU build is `tools/build-perlmutter.sh libsci-zen3`. Slurm time limits are written as `HH:MM:SS`.

**GPU nodes.** The offload moves the comm122 and comm222 terms to one A100 per run, with 4 runs per GPU node. NN-only ground states at e\_max = 8 to 12 run 2.9 to 3.3 times faster per run, which is 1.5 to 1.6 times the results per node-hour of a CPU node. NN+3N ground states gain nothing per node-hour (projection), because the 3N setup stays on the CPU. NN+3N densities should gain like the NN-only ones (projection); one e\_max = 8 density against the CPU digits is the first check of the run. A GPU node used without the offload gives half the results of a CPU node.

**Queue rules**

- The driver is a scrontab entry in the cron QOS, with `unset ${!SLURM_@}` before every `sbatch`.
- Short runs go as bundles of 16 on one full CPU node in the regular QOS. Runs of 1 to 8 hours are packed two or more per node. Jobs of 24 to 48 hours are submitted early or split into chained pieces.
- Every dependent job carries `--kill-on-invalid-dep=yes`, and fewer than 100 jobs are pending at a time.
- Expected waits for a full CPU node are about 15 minutes to 1 hour (accounting history). The probes ran in the 24 hours before a maintenance and are shorter than normal.
- The next maintenance starts on January 11, 2027, after the run.

**IMSRG(3) status**

| Where | Input | Threads | Result |
| --- | --- | --- | --- |
| Perlmutter, `libsci-zen3` build | EM NN+3N, full IMSRG(3), 16O, e\_max = 4 | 2 to 128 | Segfault in the first `comm233_pp_hhss` call, for every truncation tried |
| Perlmutter, `libsci-zen3` build | Same | 1 | Runs; first flow step after 258 s |
| Perlmutter, `libsci-zen3` build | Same at e\_max = 6 | 8 to 128 | 434 GB at 8 threads; out of memory at 32 and 128 threads |
| Perlmutter, CPU build of the GPU session | Minnesota, full IMSRG(3), 16O, e\_max = 4 | 16 | Runs; 59 to 205 s per flow step |
| Cloud workspace, GCC and OpenBLAS | Minnesota with a zero NO2B 3N file, IMSRG(3)-N7, 16O, e\_max = 2 and 3 | 1 and 2 | Finishes; same energy at 1 and 2 threads |

A NO2B input with threads and a large `e3max` do not reproduce the crash. The open candidates are the build and the size at e\_max = 4. The Perlmutter runs used the full IMSRG(3); the thesis used IMSRG(3)-N7. The first jobs of the run repeat the crashing case with the other build, with `imsrg3_n7=true`, and with `OMP_STACKSIZE=1G`.

With `imsrg3_n7=true` the code never calls `comm233_pp_hhss`, the routine of both the crash and the 434 GB allocation. In the cloud workspace the N7 switches finish 16O at e\_max = 4 (`emax_3body_imsrg=2 e3max_imsrg=6`) in 172 s with about 70 MB, where the full IMSRG(3) ran out of 7 GB. Besides the two switches, an N7 run needs `emax_imsrg`, `emax_3body_imsrg`, `e3max_imsrg`, and a `scratch` directory for the Magnus operators. The thesis runs also used `eta_criterion=1e-3` and `ds_0=0.01`, which differ from the code defaults.

## Goal and study questions

The run investigates five scientific questions. Its product is documented knowledge and findings; the code is disposable, and a new code will absorb the results for the publication calculations.

1. **Where do perturbative natural orbitals fail?** How far the MP2 density is from the IMSRG(2) density as the interaction gets harder, the nucleus heavier, and ħω moves off its optimum: occupations, negative occupations, and the subspace a truncation keeps.
2. **Does the IMSRG(2) density give a better truncated basis?** At fixed small e\_max, energies and radii against the large-space result, and their ħω dependence. At the IMSRG(2) level this exposes the MP2 failure; it gives no net saving, because the density already needs IMSRG(2) in the larger space.
3. **Does the better basis carry over to IMSRG(3)?** Convergence of the IMSRG(3) and triples corrections in the small space with IMSRG-density orbitals against MP2 orbitals, including the truncations of the three-body basis. This is where the benefit is expected.
4. **Which orbitals should the occupied states and the reference use?** Pure natural orbitals, the 2024 hybrid HF+NAT basis, or frozen natural orbitals, including the orthogonalization, the ordering by occupation, and the energy shifts against HF.
5. **What is the cheapest recipe that keeps the gain?** How large the density space must be (e\_max, E\_3max), whether one pass is enough or iteration helps, and what the final code has to implement.

The list grows during the run: a new question is added when a finding raises one, together with that finding. Later sections call questions 1 to 3 Part A and question 4 Part B.

## Run setup

| Item | Setting |
| --- | --- |
| Start | Friday, December 18, 2026, unsupervised for 10 days |
| Machine | NERSC Perlmutter, project m5410. CPU nodes: 128 cores, 512 GB. GPU nodes: 64 cores, 256 GB, 4 A100 GPUs. Jobs run up to 48 hours in the regular QOS ([queue policy](https://docs.nersc.gov/jobs/policy/), [architecture](https://docs.nersc.gov/systems/perlmutter/architecture/)). |
| Login node | Light calculations with at most 8 cores and under 16 GB |
| Base branch | `orbital_radii`: the most advanced branch of the development line, with the hybrid HF+NAT routines and the IMSRG(3) optimizations. It contains `jacNO`, `mpi_responses`, `threen_combine`, `calcium_production`, and `bleeding_edge` in full. The upstream line (`master`, `phip_fix`) has newer upstream commits but no hybrid basis. |
| Experiment branch | `nat-experiment/main`, created from `orbital_radii` with the density-matrix code as its first commit |
| Push rule | Commits go only to `nat-experiment/main` and branches made from it (`nat-experiment/<topic>`) |
| Record | `experiment/` on the experiment branch: `knowledge/` (what is established, organized by formalism), `findings/` (one numbered file per finding, with the runs and numbers behind it), and `log/` (daily status and decisions) |

The code uses no GPUs, so GPU nodes serve only as 64-core, 256 GB CPU nodes.

## Threads and their order

The five questions are partly hierarchical. They share four products, so their leads start in three levels instead of all at once, and two development threads run beside them.

*Diagram: The threads form three levels; a lead gets cycles only when its inputs exist (thread dependencies · 3 levels, 10 work packages)*

Questions 3, 4, and 5 each split into a part that can start on day 1 and a part that waits for inputs. A lead whose inputs are missing gets no cycles and costs no usage.

| Shared product | Made by | Needed by |
| --- | --- | --- |
| IMSRG(2) density matrices | question 1 | questions 2, 3, 4, and 5 |
| Basis built from a density file, including frozen natural orbitals | development thread D1 | questions 2, 3, and 5; the IMSRG part of question 4 |
| Three-body cut that saves memory | development thread D2 | the large three-body spaces of question 3; question 5 |
| Choice of basis construction (pure, hybrid, or frozen) | questions 2 and 4 | questions 3 and 5 |

**Development threads**

| Thread | Goal | Done when |
| --- | --- | --- |
| D1 Basis tooling | Read a density from file, build natural orbitals or frozen natural orbitals from it, and set the occupations used by the three-body cuts from that density. | The MP2 density written to file and read back reproduces the built-in results within 1e-6 MeV. |
| D2 Three-body cut | Apply every three-body truncation at the storage level, through one interface that takes the list of kept states: e\_max^3b and E\_3max (already there), the NAT occupation metric, the n(1 − n) metric (OccNat3Cut), and, if possible, the energy distance from the Fermi surface (dE3max). Memory then follows the number of kept states. | The five checks listed under this table pass. None of them relies on the cut code inside the commutators. |

**Checks for D2.** A storage-level cut is defined as a projection: every three-body operator keeps only matrix elements whose bra and ket states both pass the cut. The reference for that definition is independent of the existing cut code.

1. No cut: results equal the present storage within 1e-8 MeV.
2. Projection reference: with a cut, results equal a run on the present full storage, with the cuts inside the commutators switched off, in which every three-body operator is projected onto the kept states after each step.
3. Commutator unit tests: the code's tests of each three-body commutator against its m-scheme reference pass with projected random operators.
4. Limit: a cut that removes every state reproduces the IMSRG(2) result.
5. Memory: measured storage follows a count of kept states made by a separate script from the occupation numbers.

The cut inside the commutators is compared as well, but as a diagnostic. It may have bugs, and some loops apply it loosely (one uses the larger of two occupation factors as a pre-filter), so a difference from the projection reference is investigated and filed as a finding about that code.

D2 is the key code development and runs in parallel from day 1. If it is not merged by day 6, question 3 proceeds with the e\_max^3b and E\_3max cuts plus the thesis metric applied inside the commutators, after that cut has been checked against the projection reference, and reports that memory was not reduced.

## Orchestration

The run is a loop of short agent cycles started by the Slurm scheduler. Every cycle reads its state from disk and writes it back, so any cycle can die without loss and no cycle depends on an earlier conversation.

*Diagram: A script with no model calls keeps compute running; agents think only when due (orchestration · 2 schedulers, 1 script, 3 agent levels, 1 alarm)*

The hourly pulse is a plain script: it keeps jobs flowing and state saved without spending any Claude usage. It starts an agent only when that agent has something to decide.

| Role | Model | Started by | Does | Cap |
| --- | --- | --- | --- | --- |
| Pulse | none | scrontab, every hour | Harvests finished jobs, submits queued runs inside the node-hour budget, commits and pushes state, writes the heartbeat | no usage |
| Lead, one per question and one per development thread | Opus | pulse, when the thread's inputs exist and it has new results or an empty plan | Evaluates results, updates the standing answer, writes the next simple plan, queues runs, hands work to workers | 2 cycles per day each; spending cap per cycle |
| Worker | Sonnet; the checker on Opus | a lead | Sets up runs, parses outputs, makes figures. The checker re-derives a claimed finding independently before it is filed | 8 at once per lead |
| Director | Opus | pulse, twice a day | Reads the five standing answers, rebalances node-hours and cycles, rules on side inquiries, writes the daily status | 2 cycles per day |

**Plan formats**

| Level | Reader | File | Format |
| --- | --- | --- | --- |
| Whole plan | Matthias, director | This document and `experiment/PLAN.md` | Reference document by section |
| Thread plan | Opus lead | `threads/<thread>/PLAN.md` | Question, current answer, evidence, hypotheses, the next cycle’s tasks, and the stop rule. Prose where the reasoning needs it. |
| Task card | Sonnet worker | `threads/<thread>/tasks/<id>.md` | i-have-adhd rules: the first line is the action; at most 5 numbered steps with exact commands and paths; a time and node-hour estimate; one done check; one result file. No background. An unexpected finding goes into one notes line and is not followed. |
| Reports and status | Lead, Matthias | `RESULT.md` per task, `STATUS.md`, `ANSWER.md` | The first line is the result or the current answer, then the numbers, then one proposed next step |

**Remote Control.** `remoteControlAtStartup` in `~/.claude/settings.json` connects every interactive Claude Code session on Perlmutter to Remote Control at startup ([documentation](https://code.claude.com/docs/en/remote-control)). The agent cycles run headless with `claude -p`; the documentation describes auto-connect for interactive sessions only, so the cycles are not expected to appear in the Claude app. One interactive console session stays open in tmux in the work directory for the whole run. From it Matthias can read every thread’s state and write `STEERING.md`, which the leads read at the start of each cycle. Remote Control needs the normal sign-in, so the run uses no `claude setup-token` token.

**One cycle of a question lead**

1. Read the question's standing answer, its plan, and the results that arrived since the last cycle.
2. Compare each result with the expectation the plan recorded before the runs.
3. Update the standing answer: the answer, the confidence, and what would change it.
4. File findings, each after the checker confirms it.
5. Write the next plan: at most 3 studies, each one sentence and a run list, with enough runs queued for 48 hours.
6. Commit.

**Files on the experiment branch**

```text
experiment/
  RUNBOOK.md           what every cycle does; read first
  questions/Q1 .. Q5/  ANSWER.md, plan.md, queue.jsonl, results/
  knowledge/           established facts, organized by formalism
  findings/F###.md     claim, evidence, question, checker verdict
  side-inquiries.md    parked ideas, each with the finding that raised it
  state/               heartbeat, locks, usage ledger, node-hour ledger
  log/                 daily status, decisions
tools/                 pulse, submit, harvest, wake
.claude/               agent definitions, permission rules
```

**Focus rules**

- Every question has a standing answer from day 1. A lead cycle that does not improve it has to say why.
- Milestones for a first evidence-backed answer: question 1 by day 3, questions 2 and 4 by day 5, question 3 by day 8, question 5 by day 9. Day 10 is synthesis. IMSRG(3) calibration for question 3 starts on day 1, because its runs are the longest.
- An unexpected finding goes to `side-inquiries.md`. The director promotes one only while all five questions are on their milestones, and side inquiries get at most 15% of node-hours and of agent cycles.
- A new main question is added only by the director, together with the finding that raised it.

**Guardrails**

- Agents run with a fixed allow list and never wait for a prompt: Slurm commands for own jobs, file edits inside the project and scratch folders, and git on the experiment branches. A git hook rejects pushes to any other branch.
- Every submission goes through `tools/submit`, which checks the node-hour ledger and gives each run a unique job name. After a crash, the pulse matches queue entries against Slurm by that name, so no run is submitted twice.
- Calculations run as batch jobs. The login node carries the agents and light analysis within 8 cores and 16 GB.

## Code and state for parallel threads

Every agent that edits code works in its own checkout on its own branch, inside a work directory that is not a source directory. Code reaches other threads only through tested merges; the record has a single git writer.

```text
<work dir>/nat-experiment/
  main/                           checkout of nat-experiment/main: the record and the
                                  integrated code; only the pulse runs git here
  threads/<thread>/lead/          worktree of the thread branch nat-experiment/<thread>;
                                  only the lead merges here
  threads/<thread>/agents/<task>/ one worktree per code-editing worker, on its own
                                  branch nat-experiment/<thread>.<task>
  builds/<sha7>/                  one build per commit, never changed, with a BUILDINFO file
  products/                       densities and bases, each with a checksum and its source run
  runs/<thread>/<id>/             on scratch: input, log, result
```

The checkouts are git worktrees of one clone instead of separate clones. They give the same isolation, share one object store, need no network fetch per thread, and git refuses to check out one branch twice. One push hook in the shared clone covers every agent.

**Code**

1. A worker that edits code gets its own worktree and branch, created from the thread branch by a script. It edits, builds, and tests only there. At most 3 such workers run per thread at once.
2. A worker that only runs or analyzes calculations gets no checkout. It uses finished builds and writes only to its own run and work folders.
3. The lead merges a worker's branch into the thread branch after the worker's tests pass, then removes the worktree. A failed attempt is dropped by removing its worktree; a worker killed mid-task leaves its worktree in place, and the next lead cycle resumes or drops it.
4. Question threads change code only to add output. Features come from the development threads.
5. To publish, the lead merges `nat-experiment/main` into the thread branch, resolves conflicts there, and files a merge request. The director merges it only after the regression suite passes on the merged commit: the density trace checks and the reference energies for 16O at e\_max = 4 and 6 within 1e-6 MeV.
6. Every run records its build. Results from two builds are compared only if the regression suite gave the same numbers on both.

**State**

1. One writer per file. A worker writes only its own folder under `experiment/questions/<thread>/work/` in the `main/` checkout. The lead alone writes the thread's answer, plan, and queue. The pulse commits and pushes everything hourly.
2. Findings carry the thread in their name (`F-Q2-004`), so parallel leads never collide.
3. Shared knowledge files are written only by the director, from filed findings.
4. Products are never changed after creation. A lead lists the products it needs, and the pulse starts the lead only when they exist.
5. One lock per thread stops two cycles of the same lead; one global lock covers git in `main/`.

## Usage limits and wake-ups

No step waits on an agent: compute is submitted by the pulse script from queues written in advance, so a usage pause costs thinking time and no node-hours.

| Event | What happens | Recovery |
| --- | --- | --- |
| Five-hour limit hit during a cycle | The cycle ends. Its files are on disk and the next pulse saves and pushes them. | The pulse retries every hour; the first cycle after the reset continues from the files. |
| Weekly limit hit | Agent cycles fail within seconds, every hour. The pulse keeps submitting queued runs. | The first pulse after the weekly reset starts a catch-up cycle: questions 1 to 5 in order, oldest results first. |
| Login node reboot or maintenance | The scrontab job runs on another login node; Slurm keeps the batch jobs. | none needed |
| scrontab entry disabled or lost | The 24-hour wake-up job runs the pulse and reinstalls the scrontab. | within 24 hours |
| Sign-in expires | Every cycle fails and the alarm fires. | Matthias signs in again; the one-year token prevents this. |
| Perlmutter down, or no heartbeat for 26 hours | Nobody is notified. The heartbeat commit on GitHub goes stale, which is visible on demand. | Matthias decides. |

**Three wake-up layers**

1. scrontab starts the pulse every hour. It runs on a pool of login nodes and does not depend on any Claude session.
2. Every cycle submits a wake-up job with a start time 24 hours ahead and cancels the previous one, so one explicit wake-up is always pending.
3. Every cycle pushes a heartbeat commit with the status file to GitHub. Nothing outside Perlmutter watches it and nothing notifies Matthias; it shows the state of the run when he looks.

**Pacing against the weekly limit**

- Agent cycles are event-driven: no new results, no cycle.
- Every agent call carries a spending cap and logs its cost estimate to the usage ledger. The ledger enforces a daily cap, set so that the run stays near 70% of a week's limit.
- When the ledger passes 70% of the weekly budget, leads extend the queued runway from 48 to 96 hours and drop to one cycle per day.
- Opus is used for leads, the director, and the checker; everything mechanical runs on Sonnet.

**The rehearsal has to prove** what the documentation does not settle:

- Claude Code starts under scrontab, with the token, and can call `sbatch`.
- A job with a delayed start can run the pulse.
- A killed cycle and a simulated usage-limit failure both recover at the next pulse without duplicate jobs.
- The cron QOS (1/128 of a login node) is enough for one lead with 8 workers.

Sources: Claude Code documentation on [non-interactive runs](https://code.claude.com/docs/en/headless.md), [subagents](https://code.claude.com/docs/en/sub-agents.md), [scheduled tasks](https://code.claude.com/docs/en/scheduled-tasks.md), and [authentication](https://code.claude.com/docs/en/authentication); NERSC documentation on [scrontab](https://docs.nersc.gov/jobs/workflow/scrontab) and [queue policy](https://docs.nersc.gov/jobs/policy/); Claude Help Center on [usage limit messages](https://support.claude.com/en/articles/12466728-understanding-claude-error-messages).

## Background

The 2020 paper found that natural orbitals help the IMSRG only when the density is built in a large space and the many-body calculation runs in a truncated one. It names a nonperturbative density as an open refinement, and that is Part A.

| Paper | Establishes | Leaves open |
| --- | --- | --- |
| Tichai et al., 2019, [arXiv:1809.07571](https://arxiv.org/abs/1809.07571) | MP2 natural orbitals speed up model-space convergence and reduce ħω dependence in the NCSM. | Use in methods that work in an e\_max-truncated space. |
| Hoppe et al., 2021, [arXiv:2009.04701](https://arxiv.org/abs/2009.04701) | In the same space, NAT and HF give nearly the same IMSRG(2) results. Building the MP2 density at e\_max = 14 and truncating to e\_max = 6 to 10 reduces ħω dependence and speeds up convergence for 16O, 40Ca, and 78Ni. Hard interactions with an unbound HF solution give negative occupations. NAT and HF energies differ by about 1 MeV for hard interactions and by tens of keV at λ = 1.6 fm⁻¹. | A density beyond MP2. The origin of the NAT-HF energy difference. A reference state that is not the auxiliary NAT determinant. |
| Heinz et al., 2025, [arXiv:2411.16014](https://arxiv.org/abs/2411.16014) | Hybrid HF+NAT basis: HF orbitals for occupied states, Gram-Schmidt-orthogonalized MP2 natural orbitals for the rest. Built at e\_max = 16 and E\_3max = 24, truncated to e\_max = 10, with convergence shown for 48Ca. | No comparison with the pure NAT or HF basis. No test of the orthogonalization, the ordering by occupation, or the truncation for other nuclei and interactions. |

The hybrid basis is close to the frozen natural orbitals of quantum chemistry, which keep HF occupied orbitals and diagonalize only the virtual block of the MP2 density (Taube and Bartlett, 2008, [doi:10.1063/1.2902285](https://doi.org/10.1063/1.2902285)). The study includes that construction as a comparison.

**Three-body basis truncations.** Three strategies exist. The first is what production runs use today, the second is the target, and the third is a related metric already in the code.

| Strategy | Definition | Source | State in the code |
| --- | --- | --- | --- |
| e\_max^3b and E\_3max | Keep three-body states with e\_p, e\_q, e\_r ≤ e\_max^3b and e\_p + e\_q + e\_r ≤ E\_3max, in the NAT basis. | Heinz, PhD thesis (TU Darmstadt, 2024), chapter on the IMSRG(3) | Implemented with reduced storage (`emax_3body_imsrg`, `e3max_imsrg`). Convergence is systematic but slow: for 16O about 150 keV of e\_max^3b uncertainty remains, and the charge radius converges more slowly. |
| NAT occupation metric | Assign each orbital ñ\_p = 1 − n\_p if it is a hole state and ñ\_p = n\_p if it is a particle state (for valence states, the larger of the two). Keep three-body states with ñ\_p ñ\_q ñ\_r ≥ ε\_NAT. This equals the cut of Novario et al. in the hhh and ppp blocks and extends it to the mixed blocks that IMSRG(3) operators have. | Heinz, PhD thesis, chapter on calcium isotopes, following Novario et al., 2020, [arXiv:2007.06684](https://arxiv.org/abs/2007.06684) | Not implemented as a storage truncation. Target of development thread D2. |
| n(1 − n) product | Keep three-body states whose product of n\_p (1 − n\_p) over the three orbitals is above a threshold. | the code (`OccNat3Cut`) | Skips states inside the commutators and in a counting routine; the three-body storage is not reduced. D2 moves this cut to the storage level as well. |

`OccNat3Cut` is not the thesis metric. For a closed-shell reference the two nearly coincide, because n(1 − n) is close to ñ when ñ is small. They differ for valence states: the thesis metric keeps every valence orbital, while n(1 − n) can drop one whose occupation is near 0 or 1. The code also takes the absolute value of negative occupations.

The thesis expects thresholds of ε\_NAT = 1e-6 to 1e-5 to be needed. Its estimate for 54Ca in an e\_max = 6 NAT basis: storage falls from 1,422 GB (e\_max^3b = 6, E\_3max = 18) to 233 GB and 21 GB. Both occupation metrics depend directly on the occupation numbers, so this is where a better density should matter most.

## Code inventory

The pieces for both parts exist in cheshyre/imsrg, but nothing connects an IMSRG density back to the basis construction. That link is the main development item. Inventory from the branch tips on 2026-12-13.

| Capability | Where | Status |
| --- | --- | --- |
| MP2 density and natural orbitals (`HFMBPT::GetNaturalOrbitals`) | all branches | ready |
| Ordering of natural orbitals by occupation, energy, or MP2 impact (`NAT_order`) | all recent branches | ready |
| Truncation after basis construction (`emax_imsrg`, `e3max_imsrg`) | all recent branches | ready |
| Hybrid HF+NAT (`UseHFForHoleStates`), plus a variant that also keeps HF valence states (`UseHFForHoleAndValenceStates`) | `orbital_radii`, `calcium_production`, `ca_orbital_radii`, `mpi_responses`, `bleeding_edge`; not on `master` | ready |
| Density operator `OBD_<i>_<j>` (symmetrized a†\_i a\_j), evolved with the Magnus operator; its zero-body part is one density-matrix element | all branches | ready, one operator per element |
| Distribution of operators over MPI ranks | `mpi_responses` | ready |
| Perturbative triples (`perturbative_triples`) and IMSRG(3) | recent branches | ready |
| Full density matrix in the basis of the IMSRG calculation (`compute_obdm=true`), written to file with its occupation numbers, and a trace check of every one-body scalar operator against its IMSRG(2) expectation value | patch on `orbital_radii` | ready, tested at small e\_max |
| Density from file as input to the basis construction, and frozen natural orbitals (diagonalize the particle block only) | none | to write |
| All density elements from one transformation (adjoint of the BCH series) | none | optional, behind gate G1 |

The density evaluation passes its first checks with the Minnesota potential. For 16O at e\_max = 4 in the HF basis, the trace gives Z = N = 8 within 2e-10, and the trace with the one-body proton r² operator matches the IMSRG(2) expectation value of 53.79 fm² within 7e-9 fm². The same holds for 4He at e\_max = 3 and for 16O in a hybrid HF+NAT basis truncated from e\_max = 4 to 3.

The nonperturbative density is

```latex
\gamma_{pq} = n_p\,\delta_{pq} + \langle \Phi |\, e^{\Omega} :\!a^\dagger_p a_q\!: e^{-\Omega} \,| \Phi \rangle
```

Only elements within one (l, j, t\_z) block are nonzero. That is 190 symmetric elements at e\_max = 8, 322 at e\_max = 10, 504 at e\_max = 12, and 744 at e\_max = 14, each a separate operator transformation with the existing code.

## Method variants

Seven bases are compared at the same small e\_max. B0 to B3 need no new density code and form the baseline; B4 to B6 use the IMSRG(2) density.

| ID | Density | Occupied orbitals | Purpose |
| --- | --- | --- | --- |
| B0 | none | HF | baseline |
| B1 | MP2 | NAT | 2020 paper |
| B2 | MP2 | HF, then Gram-Schmidt | 2024 hybrid |
| B3 | MP2, particle block only | HF | frozen natural orbitals |
| B4 | IMSRG(2) | NAT | Part A, pure |
| B5 | IMSRG(2) | HF (hybrid and frozen) | Part A with an HF reference |
| B6 | IMSRG(2), iterated once | as B5 | stretch |

**Three model spaces.** The basis is built in e\_big, the IMSRG(2) density is computed in e\_dens, and the final calculation runs in e\_small.

1. HF and the MP2 density in e\_big = 14, with e\_big = 16 in the truncation test.
2. Truncate the MP2 hybrid basis (B2) to e\_dens = 10 and solve IMSRG(2) there. This keeps the HF reference and carries the large-space information into the density.
3. Transform the `OBD` operators, assemble the density, diagonalize it, and truncate to e\_small = 6, 8, or 10.

**Validation tests.** All five must pass before any B4 to B6 production run (gate G2).

- T1 Trace: the density sums to N and Z within 1e-6, because the number operator commutes with Ω.
- T2 Symmetry and block structure: no element outside the (l, j, t\_z) blocks above 1e-10.
- T3 Linearity: for a one-body operator, Tr(γ O) equals the zero-body part of the directly evolved operator within 1e-6. Test with the kinetic energy and the one-body r².
- T4 Perturbative limit: for 1.8/2.0 EM at e\_max = 4, the IMSRG density approaches the MP2 density as the interaction is scaled down.
- T5 Round trip: the MP2 density written to file and read back reproduces the built-in B1 energy within 1e-6 MeV.

## Investigation of the 2024 hybrid basis

The 2024 paper makes five claims and choices for the hybrid HF+NAT basis that rest on experience. Each gets a test that uses only MP2 densities, so Part B runs from day 3 regardless of Part A.

| ID | Claim or choice in the paper | Test | Metric |
| --- | --- | --- | --- |
| H1 | The hybrid basis keeps the convergence of the NAT basis. | B0, B1, B2, and B3 at e\_small = 6, 8, and 10 | error against the large-space reference; ħω spread |
| H2 | The orthogonalization changes the natural orbitals only slightly. | norm removed per orbital; Gram-Schmidt against Löwdin against frozen natural orbitals (B3) | removed norm; energy and radius differences between the three |
| H3 | An HF reference avoids the unexpected energy shifts of the NAT reference. | E(B2) − E(B0) against E(B1) − E(B0) at e\_small = 10, including the hard interaction | shift in keV |
| H4 | Building at e\_max = 16 and E\_3max = 24, then truncating to e\_max = 10, is converged. | e\_big = 12, 14, and 16 crossed with e\_small = 6, 8, 10, and 12 for 48Ca | E, R\_ch, and R\_skin against the paper's stated 500 keV, 0.002 fm, and 0.0015 fm |
| H5 | Natural orbitals are ordered by magnitude of occupation before truncation. | `NAT_order` = occupation, energy, and mp2 | same as H1 |

H5 matters because truncation keeps the lowest-ordered orbitals in each (l, j, t\_z) block, so the ordering decides which radial functions survive. Negative occupations make the three orderings differ most for hard interactions.

Stretch item H6: HF orbitals for valence states as well, tested on the 48Ca 2⁺ energy in the valence-space IMSRG.

## Systems, interactions, and observables

Runs are ranked in three tiers; the agent finishes a tier before it starts the next and drops from the bottom when time runs short.

| Tier | Nuclei | Interactions | ħω (MeV) | Spaces | Bases |
| --- | --- | --- | --- | --- | --- |
| 1 (must) | 16O, 40Ca | 1.8/2.0 EM; one hard interaction | 12, 16, 24 | e\_big = 14, e\_dens = 10, e\_small = 6, 8, 10 | B0 to B5 |
| 2 (should) | 48Ca; 16O for the last two items | adds ΔNNLO\_GO(394) | 16 | adds e\_big = 16 (H4), e\_dens = 12 (16O) | B0 to B5; IMSRG(3) at e\_small = 4 and 6; perturbative triples at e\_small = 6 and 8 |
| 3 (stretch) | 78Ni; 48Ca valence space | 1.8/2.0 EM | 16 | as Tier 1 | B6, H6 |

**Reference.** Each case is compared with HF-basis IMSRG(2) at e\_max = 12, or e\_max = 14 if calibration shows it fits in memory.

**Observables.** Ground-state energy and charge radius for all cases; neutron skin for 48Ca; triples correction in Tier 2.

**Diagnostics, saved for every basis.**

- Occupation numbers, with count and size of negative ones.
- Distance between the MP2 and IMSRG densities per block, and principal angles between the truncated subspaces they select.
- Reference energy minus HF energy.
- Flow convergence, number of steps, wall time, and peak memory.

## Compute budget and schedule

The estimates in this section were made for one 100 GB node before the Perlmutter measurements. The measured costs are in Preparation results, and the run list is resized from them at gate G1.

The 12 Tier 1 densities are the largest item, at 60 to 190 node-hours of the 240 available. All numbers in the table are my estimates, not measurements; the day-1 calibration (gate G1) replaces them and resizes the run list.

| Run type | Wall time (estimate) | Peak memory (estimate) |
| --- | --- | --- |
| IMSRG(2), e\_max = 8 | 0.3 h | 5 GB |
| IMSRG(2), e\_max = 10 | 1.5 h | 15 GB |
| IMSRG(2), e\_max = 12 | 8 h | 45 GB |
| IMSRG(2), e\_max = 14 | over 24 h | near or above 100 GB |
| HF and MP2 density, e\_max = 14 to 16 | 0.5 to 2 h | 20 to 40 GB |
| One density, e\_dens = 10 (322 transformations) | 5 to 16 h | 20 GB |
| One density, e\_dens = 12 (504 transformations) | 40 to 70 h | 60 GB |

Tier 1 also needs 216 final runs (12 cases, 6 bases, 3 values of e\_small), about 130 job-hours run four at a time. Densities run two at a time beside them.

*Diagram: Two days of setup and gates, six of production, then a freeze on day 9 (10-day schedule · 6 lanes, 5 gates)*

Part B and the baselines start on day 3 and do not depend on the density code. The two density lanes run only if the validation gate G2 passes on day 2.

## Unsupervised operation

The agent never waits for input: five gates have fixed outcomes, and every other choice is logged and made by rule.

| Gate | When | Check | If it fails |
| --- | --- | --- | --- |
| G0 | day 1 | The code builds, its unit tests pass, and B0 and B1 for 16O at e\_max = 6 match a run of the unmodified branch within 1e-6 MeV. | Stop and write a failure report. Nothing else is trustworthy. |
| G1 | day 1 | Calibration: one density at e\_dens = 10 costs under 8 h, and the measured memory of each run type is recorded. | Use e\_dens = 8 for the ħω scan, keep e\_dens = 10 at ħω = 16 only, and start the adjoint implementation if code changes are allowed. |
| G2 | day 2 | Validation tests T1 to T5 pass. | Halt B4 to B6. Part B and the baselines continue, and the report documents the failing test. |
| G3 | day 6 | At least 70% of Tier 1 is done. | Drop Tier 3, then the e\_dens = 12 run, then ΔNNLO\_GO, in that order. |
| G4 | day 9, 12:00 | none | Freeze: no new runs start; day 10 is analysis only. |

**Rules.**

- One directory per run, holding input, log, and a parsed JSON result. A manifest lists every planned run and its status, and the launcher skips runs that are done, so a restart loses at most the runs in flight.
- Each job stays under 85% of its node's memory and inside the 48-hour job limit. A job above three times its calibrated wall time is killed and marked.
- A flow that does not converge is retried once with a halved step size, then marked. Negative occupations are data, not errors.
- Code changes are committed and pushed only to the experiment branch and branches made from it. Raw logs are never deleted.
- `STATUS.md` holds a daily digest of at most 10 lines: done, running, next. `DECISIONS.md` records each choice the agent made and why.

## Deliverables and success criteria

The run ends with a report that gives a verdict on each study question, with the criteria fixed before the first production run.

**Deliverables**

- Knowledge base (`experiment/knowledge/`): what is established about the densities, the bases, and the recipes, written so that the new code can be built from it without reading this code.
- Findings (`experiment/findings/`): one numbered file per finding, with the claim, the evidence (runs, numbers, figure), and the question it answers.
- Report: a verdict on each question, a results table, and the list of dropped runs.
- Data archive: the manifest, one JSON result per run, raw logs, and all density matrices.
- Experiment branch with the code as used. It is not maintained after the run.

**Criteria**

| Question | Counts as a gain or as supported | Counts as no effect |
| --- | --- | --- |
| Part A, convergence | At e\_small = 8, B4 or B5 cuts the error in E and R\_ch against the reference, or the ħω spread, by at least 30% relative to B1 in at least 8 of the 12 Tier 1 cases. | Within 10% of B1. A clean null result is a valid outcome. |
| Part A, hard interactions | Negative occupations vanish or shrink by a factor of 10, and the criterion above holds for the hard interaction. | Negative occupations of similar size. |
| Part A, payoff | The IMSRG(3) and triples corrections change less between successive e\_small than with B1 or B2. | Same distance within 10%. |
| Part B, H1 to H5 | Each gets supported, not supported, or inconclusive, with the numbers behind it. |  |

**Before the launch.** Once this plan is frozen, it gets a launch prompt for the unsupervised session and a preflight checklist (node access, matrix-element files, branch, scratch space).
