# Inputs, input lines, builds, and measured costs

Everything here was checked against the code or measured on Perlmutter unless marked. Sources: `experiment/prep/SYNTHESIS.md`, `experiment/knowledge/imsrg3-n7-recipe.md`, and `experiment/prep/e8/REPORT.md`.

## Matrix elements (read-only)

Root: `/pscratch/sd/h/heinzm/MEs/` (listing by Matthias, December 17, 2026). On that day every file there was at hw = 16 MeV. More frequencies are being copied from JUDAC; see "Other frequencies" below. Until a frequency has arrived and passed its check, use `hw=16`.

### Interactions used in the study

| Key | Directory | Two-body file | 3N file (NO2B) | Role |
|---|---|---|---|---|
| EM1.8/2.0 | `1820_EM_magic` | `TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax18_e2max36.me2j.gz` | `NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin` | Primary. All threads, all nuclei. |
| DN2LOGO394 | `Delta_N2LOGO_394` | `TwBME-HO_NN-only_DN2LOGO394_bare_hw16.0_emax18_e2max36.me2j.gz` | `NO2B_ThBME_3NFJmax15_DN2LOGO394_IS_hw16.0_ms18_36_24.stream.bin` (top level, never the copy in `old/`) | Second family. 16O and 40Ca in Q1, Q2, Q4. |
| EM2.0/2.0 | `2020_EM` | `TwBME-HO_NN-only_N3LO_EM500_srg2.0_hw16.0_emax18_e2max36.me2j.gz` | `NO2B_ThBME_3NFJmax15_2.0_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin` | Hardness step. 16O. |
| EM2.2/2.0 | `2220_EM` | `TwBME-HO_NN-only_N3LO_EM500_srg2.2_hw16.0_emax18_e2max36.me2j.gz` | `NO2B_ThBME_3NFJmax15_2.2_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin` | Hardness step. 16O. |
| NNLOsat | `NNLOsat` | `TwBME-HO_NN-only_N2LO_sat_bare_hw16.0_emax18_e2max36.me2j.gz` | `NO2B_ThBME_N2LOsat_3NFJmax15_IS_hw16_ms18_36_24.stream.bin` | Hard case. 16O. |

The hardness series for "where do perturbative natural orbitals fail" is EM1.8/2.0, EM2.0/2.0, EM2.2/2.0 (same family, rising resolution scale of the NN part), then NNLOsat. The unevolved N3LO interaction of the plan is not available. A frequency away from the optimum is a second way to make the problem harder, once the files below have arrived.

Also present, not used unless the director decides so: `1820_EM_7.5`, `1820_sim_7.5`, `2020_PWA`, `Delta_N2LOGO_450`, `Fast_rigorous`, `N3LO_texas`, 34 directories `NIsample*` (two-body files only up to emax 14), half-precision files `NO2B_half_*_ms18_36_28` in `1820_EM_magic`, `2020_EM`, `2020_PWA`, `2220_EM`, and files with `ms16_32_24`.

### Other frequencies (transfer from JUDAC started December 17, 2026; low bandwidth, may take days)

| Interaction | Frequencies on the way | Files at those frequencies |
|---|---|---|
| EM1.8/2.0, DN2LOGO394, EM2.2/2.0, EM2.0/2.0 | hw = 12 and 20 | Same names as at hw = 16 with `hw12.0`, `hw20.0`: two-body `emax18_e2max36`, 3N `ms18_36_24` |
| NNLOsat | hw = 12, 14 | hw 12: two-body `emax18_e2max36`, 3N `NO2B_ThBME_N2LOsat_3NFJmax15_IS_hw12.0_ms16_32_24.stream.bin` (limits 16, 32, 24). hw 14: two-body `emax16_e2max32` (limits 16, 32, 16), 3N `..._IS_hw14_ms18_36_24.stream.bin` |

Rules:
- State on December 17: EM1.8/2.0 at hw = 12 and 20 has arrived (both files each). Still on the way, in this order: EM2.0/2.0, EM2.2/2.0, DN2LOGO394 (12 and 20 each), then NNLOsat (12, 14). hw = 10 is not being copied yet. There is no transfer log: list the directory to see what has arrived.
- A file under its final name is complete; unfinished files sit in `.rsync-partial/` inside each directory. Never read from `.rsync-partial/`. The size check below is the proof that a 3N file is complete.
- A frequency is usable when both of its files exist and the 3N file passes the size check below. Set `hw=<value>` and the limits from the file names.
- Use other frequencies for 16O first (Q1: the hw dependence of the gap between MP2 and IMSRG densities; Q2: the gain at hw = 12 and 20 against 16). Other nuclei at other frequencies only if the director allows it.

### Input lines

```
2bme=/pscratch/sd/h/heinzm/MEs/<directory>/<two-body file>
fmt2=me2j file2e1max=18 file2e2max=36 file2lmax=18 hw=16
3bme=/pscratch/sd/h/heinzm/MEs/<directory>/<3N file>
3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 e3max=24 no2b_precision=single
```

- The limits follow the file names: `emax18_e2max36` gives `file2e1max=18 file2e2max=36 file2lmax=18`; `emax16_e2max32` gives 16, 32, 16; `ms18_36_24` gives `file3e1max=18 file3e2max=36 file3e3max=24`.
- NN-only: replace the two 3N lines by `3bme=none`.
- The measurements in the cost table below used the `emax16_e2max32` two-body file of EM1.8/2.0; the `emax18` file is larger to read.

### Precision of the 3N files: check before the first use of each file

The code does not detect a wrong `no2b_precision`; the run then gives wrong numbers without an error. Only the EM1.8/2.0 `ms18_36_24` file is confirmed as single precision (by Matthias). For every other file, compare its size in bytes (`ls -l`) with the number of matrix elements:

| Limits in the file name | Elements | Size if single (4 bytes) | Size if half (2 bytes) |
|---|---|---|---|
| `ms18_36_24` | 12,928,987,250 | 51,715,949,000 | 25,857,974,500 |
| `ms18_36_28` | 56,271,875,275 | 225,087,501,100 | 112,543,750,550 |
| `ms16_32_24` | 12,029,312,490 | 48,117,249,960 | 24,058,624,980 |
| `ms14_28_24` | 10,062,917,110 | 40,251,668,440 | 20,125,834,220 |

A file whose size matches neither value is not used. Thread Q1 records the check for the five interactions above in `<workdir>/products/Q1/ME_INVENTORY.md` in its first cycle; no thread uses an interaction other than EM1.8/2.0 before its line is there. As a second check, the 16O HF energy with the 3N file must differ from the NN-only one by a physically sensible amount (tens of MeV, not thousands).

Pitfalls: the code defaults are `file2e1max=12` and `e3max=12`, both wrong for these files.

## Nuclei

`A=16 reference=O16 valence_space=O16`, `A=40 reference=Ca40 valence_space=Ca40`, `A=48 reference=Ca48 valence_space=Ca48`, `A=78 reference=Ni78 valence_space=Ni78`.

## Bases (IDs as in `experiment/PLAN.md`, section "Method variants")

| ID | Input | Note |
|---|---|---|
| B0 | `basis=HF emax=<e_small>` | HF solved in the small space |
| B1 | `basis=NAT emax=<e_big> emax_imsrg=<e_small>` | MP2 natural orbitals, 2020 paper |
| B2 | B1 + `use_HF_reference_in_NAT=true` | 2024 hybrid HF+NAT |
| ordering | `NAT_order=occupation` (default), `energy`, or `mp2` | which orbitals a truncation keeps |
| reference | `basis=HF emax=12` (14 costs 1.1 to 1.5 node-hours and 119 to 144 GB) | large-space comparison |

B3 (frozen natural orbitals) and B4 to B6 (bases from the IMSRG(2) density) need thread D1's build.

Every run: `method=magnus`. Observables: `Operators=Rp2,Rn2,R2_p1,R2_n1` (`Rp2c`, `Rn2c`, `Rso2` also exist).

## Density, triples, IMSRG(3)

- One-body density: add `compute_obdm=true`. Output: `<intfile>_OBDM.dat` (matrix elements and occupation eigenvalues per block), in the basis of the IMSRG calculation. The run prints trace checks (`OBDM_trace_Z`, `OBDM_trace_N`, and `<op>_OBDM_trace` against `<op>_IMSRG` for one-body operators).
- Perturbative triples: add `perturbative_triples=true`. Cheap: 2.6 / 21.5 / 144 s extra at emax 6 / 8 / 10.
- IMSRG(3)-N7: add `IMSRG3=true imsrg3_n7=true imsrg3_mp4=false discard_residual_input3N=true scratch=AUTO` plus the truncations `emax_3body_imsrg=<n> e3max_imsrg=<n>` (and `emax_imsrg` with a natural-orbital basis). `scratch=AUTO` is replaced by a per-run directory by `nat.py bundle`. Never run the full IMSRG(3) (without `imsrg3_n7`): it crashed with 2 or more threads and needed 434 GB at emax 6 on Perlmutter. Thesis solver settings for IMSRG(3) runs: `eta_criterion=1e-3 ds_0=0.01`; use the same in the IMSRG(2) run you compare with.

## Builds

- `baseline`: `/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++` (density code included; passes the build check). Use it unless you need changed code.
- `gpu`: `/pscratch/sd/h/heinzm/nat-prep/gpu/builds/gpu2/imsrg++` (same code with the GPU offload; passes the build check). Only with the `gpu-shared-*` layouts.
- Changed code: commit in your checkout, then `nat.py build --thread <T> --worktree <checkout>`. The binary appears under `<workdir>/builds/<commit>/libsci-zen3/imsrg++`; it is usable when the `CHECK` file next to it shows `EHF = -104.7160805` and `Core Energy = -142.649636`.
- GPU offload build of changed code: `nat.py build ... --gpu`. Before its first use, one run must match the CPU digits.

## Measured costs (1.8/2.0 EM NN+3N, 16O, hw 16; 48Ca costs about 2x per density)

Sources: `experiment/prep/e8/REPORT.md` (emax 8 workloads, December 17) and `experiment/prep/SYNTHESIS.md` (the rest).

| Workload | Layout | Build | Wall per run | Memory per run | Runs per node-hour |
|---|---|---|---|---|---|
| IMSRG(2), HF basis, emax 8 | `cpu-32x4` | baseline | 13 min | 8 GB | 149 |
| IMSRG(2), HF basis, emax 8, with density | `gpu-shared-4x4` | gpu | 27 min | 8 GB host, 0.8 GB GPU | 35.5 per GPU node (CPU `cpu-32x4`: 22.5, 85 min) |
| NAT 12 -> 8 + IMSRG(2) | `cpu-6x21` | baseline | 35 min | 57 GB | 10.4 |
| NAT 14 -> 8 + IMSRG(2) | `cpu-4x32` | baseline | 43 min | 77 GB | 5.6 |
| NAT 14 -> 8 + IMSRG(2) + density | `cpu-4x32` | baseline | 62 min | 77 GB | 3.9 |
| NAT 14 -> 8 + IMSRG(2) + density, 48Ca | `cpu-4x32` | baseline | 94 min | 77 GB | 2.6 (derived) |
| IMSRG(2), emax 10 | `cpu-16x8` | baseline | 42 min | 28 GB | 22.6 |
| IMSRG(2), emax 12 | `cpu-8x16` | baseline | 1.6 h | 57 GB | 5.1 |
| IMSRG(2), emax 14 | `cpu-4x32` (derived) | baseline | 4.3 h at 128 threads | 119 to 144 GB | about 0.8 (derived) |
| NAT 14 -> 10 + IMSRG(2) | `cpu-4x32` | baseline | 54 min | 85 GB | 4.5 |
| NAT 16 -> 10 + IMSRG(2) | `cpu-4x32` | baseline | 83 min | 105 GB | 2.9 |
| Density, HF basis, emax 10 | `cpu-8x16` | baseline | 4.7 h | 28 GB | 1.7 |
| Density, emax 12 | `cpu-4x32` (estimate) | baseline | 22 to 33 h (derived) | 57 to 63 GB | 0.1 to 0.3 (derived) |
| Density, emax 14 | not affordable | | | | |

What the measurements mean for planning:

- **A natural-orbital run is almost all setup.** At 14 -> 8 the IMSRG(2) flow takes 2 minutes; 91 to 96% of the wall time is reading the 3N file, HF at the large emax, and the normal ordering. The cost of a run is set by `emax` of the basis, not by `emax_imsrg`. Every extra truncation or ordering variant pays the full setup again, so choose scans carefully, and prefer `emax` 12 over 14 where the question allows it.
- **Packing is limited by memory**: 77 GB per run for a basis at emax 14, 57 GB at emax 12. More than 4 (emax 14) or 6 (emax 12) runs per node gains nothing.
- **GPU nodes pay only for densities in the HF basis** (the density transformations go through the offloaded commutators): 1.6x a CPU node per node-hour, and the GPU allocation is much larger. Natural-orbital runs stay on CPU nodes. Results with the `gpu` build agree with the CPU build to all printed digits (16O, emax 8). Densities at emax 10 on a GPU are not measured: validate one run first (`gpu-shared-1x16`).
- **IMSRG(3)-N7 runs with the real input** (no crash at 16, 48, and 64 threads):

| Run (16O) | Threads | Seconds per flow step | Flow steps | Peak memory |
|---|---|---|---|---|
| HF emax 4, `emax_3body_imsrg=2 e3max_imsrg=6` | 16 | 1.3 | 111 (finished) | 0.2 GB |
| HF emax 6, `emax_3body_imsrg=4 e3max_imsrg=6` | 48 | 12.5 | 109 (finished, 26 min) | 1.6 GB |
| NAT 12 -> 8, `emax_3body_imsrg=4 e3max_imsrg=6` | 64 | 28 (setup 15 min) | 32 of about 110 (cut at 30 min) | under 66 GB |

## Queue rules (enforced by `nat.py` where possible)

- Time limits as `HH:MM:SS`. Request the measured time times 1.5.
- Short runs go as bundles on a full node in the regular QOS. Waits measured on December 17: 0.3 to 10 minutes for every shape, including 24 h and 48 h CPU nodes and GPU slots; expect up to 1 hour on busy days.
- A job of more than 24 hours is submitted as early as possible.
- GPU work goes through the `gpu-shared-*` layouts (one A100, 16 cores, 64 GB per job). A run on a GPU must start inside an `srun` step that holds the GPU; `nat.py bundle` does that.
