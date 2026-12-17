# IMSRG(3)-N7: which input parameters matter

Source: the thesis production job script for 40Ca (1.8/2.0 EM, hybrid HF+NAT basis, emax 16 -> emax_imsrg 10, e3max_imsrg 9, emax_3body_imsrg 6, 96 threads, 355 GB), read against the code at `nat-experiment/main` (`src/imsrg++.cc`, `src/Parameters.hh`, `src/Commutator.cc`). Dec 17, 2026.

## Required

| Parameter | What it does in the code |
|---|---|
| `IMSRG3=true` | Turns on the three-body commutator terms. |
| `imsrg3_n7=true` | Skips every term in the `if (not use_imsrg3_n7)` block of the commutator dispatch: `comm233_pp_hhss`, `comm233_phss`, `comm332_ppph_hhhpss`, `comm332_pphhss`, `comm333_ppp_hhhss`, `comm333_pph_hhpss`. Kept: `comm330ss`, `comm331ss`, `comm231ss`, `comm132ss`, `comm232ss`, `comm223ss`, `comm133ss`. |

The Perlmutter crash (segfault with 2 or more threads) and the 434 GB allocation of the CPU prep session were both in `comm233_pp_hhss`. With `imsrg3_n7=true` that routine is never called.

## In the script, but no effect with this input

| Parameter | Why |
|---|---|
| `imsrg3_mp4=false` | Code default. (`true` would also skip `comm331ss`, `comm231ss`, `comm132ss`.) |
| `discard_residual_input3N=true` | Sets the particle rank of the normal-ordered Hamiltonian to 2. With `3bme_type=no2b` the rank is 2 already. It matters only with a full 3N input file. |
| `threebody_threshold=0.0`, `only_2b_omega=false`, `only_2b_omega_at_end=false`, `reduced_232_impl=false`, `denominator_delta=0.0`, `BetaCM=0.0`, `dsmax=0.5`, `omega_norm_max=0.25`, `method=magnus`, `valence_file_format=tokyo` | All code defaults. |

Keep the first two explicit in input lines for the record; they change nothing.

## Needed in practice, values are study variables

| Parameter | Role | Thesis value (40Ca) |
|---|---|---|
| `emax_imsrg` | One-body truncation of the IMSRG model space after the basis is built at `emax` | 10 (basis at 16) |
| `emax_3body_imsrg` | One-body truncation for three-body operators. Default: `emax_imsrg`, which is not affordable. | 6 |
| `e3max_imsrg` | E3max for three-body operators. Default: min(`e3max`, 3 x `emax_imsrg`). | 9 |
| `scratch=<directory>` | Magnus operators are written to disk when Omega is split, not kept in memory. Each Omega has a three-body part. Use one empty directory per run. | set |

Setting any of the three truncations makes the code build a separate IMSRG model space (`modelspace_imsrg`).

## Solver settings that differ from the code defaults (not specific to N7)

| Parameter | Thesis | Default | Note |
|---|---|---|---|
| `eta_criterion` | 1e-3 | 1e-6 | Looser convergence, fewer flow steps. Open: use the same value for the paired IMSRG(2) run, and check the sensitivity once at IMSRG(2). |
| `ds_0` | 0.01 | 0.5 | Small first step. |
| `smax` | 100 | 200 | Only matters if the flow does not converge. |
| `write_omega` | true | false | Keeps Omega on disk after the run; needed only to transform operators later. |

## Not taken over

Paths, `file2*`/`file3*` limits (they follow the files), `Operators`, the nucleus, the basis choice (`basis=NAT use_HF_reference_in_NAT=true emax=16 e3max=24` is the 2024 hybrid basis, a study variable), Slurm settings.

## Checks (cloud workspace, GCC + OpenBLAS, 2 threads, 16O, Minnesota with a zero NO2B 3N file)

- emax 4, `emax_3body_imsrg=2 e3max_imsrg=6`, the four switches above, `scratch` set: finishes in 172 s, Core Energy -142.416022, peak memory about 70 MB. **Pass.**
- Same model space with the full IMSRG(3) (no `imsrg3_n7`): killed for lack of memory (7 GB limit) in the first `comm233_pp_hh` call.
- emax 3, `emax_3body_imsrg=2`: same Core Energy -127.588689 at 1 and 2 threads. **Pass.**

Not verified: IMSRG(3)-N7 with the real 1.8/2.0 EM input on Perlmutter (Part E of `experiment/prompts/prep-e8.md`), and memory and time at production sizes.
