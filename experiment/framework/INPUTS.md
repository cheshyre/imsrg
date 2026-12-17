# Inputs, input lines, builds, and measured costs

Everything here was checked against the code or measured on Perlmutter unless marked. Sources: `experiment/prep/SYNTHESIS.md`, `experiment/knowledge/imsrg3-n7-recipe.md`, and `experiment/prep/e8/REPORT.md` if it exists (read it: it is newer than this file for emax = 8 layouts, GPU use, and IMSRG(3)-N7 on Perlmutter).

## Matrix elements (read-only)

Directory: `/pscratch/sd/h/heinzm/MEs/1820_EM_magic/` (1.8/2.0 EM). Other directories may exist under `/pscratch/sd/h/heinzm/MEs/`; thread Q1 lists them in its first cycle in `<workdir>/products/Q1/ME_INVENTORY.md`. The files fix `hw`: these are hw = 16 MeV only.

```
2bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz
fmt2=me2j file2e1max=16 file2e2max=32 file2lmax=16 hw=16
3bme=/pscratch/sd/h/heinzm/MEs/1820_EM_magic/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin
3bme_type=no2b file3e1max=18 file3e2max=36 file3e3max=24 e3max=24 no2b_precision=single
```

- NN-only: replace the two 3N lines by `3bme=none`.
- Pitfalls: the code defaults are `file2e1max=12` and `e3max=12`, both wrong for these files. The 3N file is single precision and the code does not detect a mismatch. The two-body file limits the basis to `emax` 16 or less.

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
- Changed code: commit in your checkout, then `nat.py build --thread <T> --worktree <checkout>`. The binary appears under `<workdir>/builds/<commit>/libsci-zen3/imsrg++`; it is usable when the `CHECK` file next to it shows `EHF = -104.7160805` and `Core Energy = -142.649636`.
- GPU offload build: `nat.py build ... --gpu`. Use it only for the workloads `experiment/prep/e8/REPORT.md` recommends, and only after one run matched the CPU digits.

## Measured costs on a packed CPU node (1.8/2.0 EM NN+3N, 16O; 48Ca costs about 2x per density)

| Workload | Layout | Wall per run | Memory per run | Node-hours per run |
|---|---|---|---|---|
| IMSRG(2), emax 8 | cpu-16x8 | 7 min | 8 GB | 0.008 |
| IMSRG(2), emax 10 | cpu-16x8 | 42 min | 28 GB | 0.044 |
| IMSRG(2), emax 12 | cpu-8x16 | 1.6 h | 57 GB | 0.20 |
| IMSRG(2), emax 14 | cpu-4x32 (derived) | 4.3 h at 128 threads | 119 to 144 GB | 1.1 to 1.5 (derived) |
| NAT 14 -> 10 + IMSRG(2) | cpu-4x32 | 54 min | 85 GB | 0.22 |
| NAT 16 -> 10 + IMSRG(2) | cpu-4x32 | 83 min | 105 GB | 0.35 |
| Density, emax 8 | cpu-8x16 | 28 min | 8 GB | 0.06 |
| Density, emax 10 | cpu-8x16 | 4.7 h | 28 GB | 0.58 |
| Density, emax 12 | cpu-4x32 (estimate) | 22 to 33 h (derived) | 57 to 63 GB | 3 to 8 (derived) |
| Density, emax 14 | not affordable | | | |

Building a natural-orbital basis at emax 14 takes about 20 minutes at 128 threads before the IMSRG starts (read 3N, HF, MP2). IMSRG(3)-N7 costs on Perlmutter are not measured yet unless `experiment/prep/e8/REPORT.md` has them.

## Queue rules (enforced by `nat.py` where possible)

- Time limits as `HH:MM:SS`. Request the measured time times 1.5.
- Short runs go as bundles on a full node in the regular QOS. Expected wait for a CPU node: 15 minutes to 1 hour.
- A job of more than 24 hours is submitted as early as possible.
- GPU shared (one A100, 16 cores, 64 GB) starts within minutes; full GPU nodes in regular wait hours.
