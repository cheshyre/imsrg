# Result Q5-4-A

At emax 8 all 8 cheap e_dens variants (O16 and Ca40; eta2, eta3, w1, ns) match their default-density partners in energy to at most 0.7 MeV (ns) and in the density to at most 7.5e-3 per matrix element, with the e_small 6 subspace occupation changed by at most 2.4e-5 (measured and derived, from `data/cheap_dens.csv`).

## Numbers
All rc = 0 (the Ca40 w1 run had no rc when first listed and had rc 0 when the script ran; the table includes it). args.txt of each run differs from the partner (`runs/Q1/d8gpu/<nuc>_EM1820_B0_ebig8_edens8`) only in intfile, flowfile and the one variant setting (checked by diff).
Variant minus partner, from `L/data/cheap_dens.md` (L = experiment/threads/Q5):

| variant | dE O16 (MeV) | dE Ca40 | N_comm ratio O16 / Ca40 | Magnus ops O16 / Ca40 (partner 6 / 11) | max d_gamma O16 / Ca40 | subspace diff e6 O16 / Ca40 |
|---|---|---|---|---|---|---|
| eta2 | 2.1e-3 | 1.8e-3 | 0.929 / 0.966 | 6 / 11 | 1.4e-3 / 1.05e-3 | -7.7e-7 / -2.1e-6 |
| eta3 | 4.5e-5 | 1.6e-5 | 0.943 / 0.976 | 6 / 11 | 1.9e-4 / 8.0e-5 | -2.0e-8 / -8.2e-9 |
| w1 | -4.3e-2 | -1.8e-2 | 0.580 / 0.515 | 2 / 4 | 7.0e-4 / 2.5e-4 | -4.3e-8 / -2.2e-8 |
| ns | -0.319 | -0.705 | 0.584 / 0.396 | 1 / 1 | 5.4e-3 / 7.5e-3 | -2.3e-6 / -2.4e-5 |

- Traces Z, N: 8 (O16) and 20 (Ca40) to within 4.3e-9 in every run. R2_p1 and R2_n1 OBDM trace minus own IMSRG value: below 4e-8 in every run (csv). R2_p1 trace minus partner's (a physical change of the radius-type operator, not a consistency error): eta3 -1.2e-2 / -1.3e-2, w1 +1.5e-2 / +1.1e-2, eta2 -8.8e-2 / -0.19, ns +0.11 / +0.33 (O16 / Ca40).
- Largest eigenvalue difference equals the largest element difference within a few percent in every run (blocks in the md); absolute-value comparison gives the same numbers, so no phase flips.
- Wall times (variant vs partner): O16 w1 997 s vs 1232 s, Ca40 w1 1293 s vs 1901 s, eta runs slower (1461-2121 s); GPU sharing differed, so the cost statement rests on commutator counts: eta ~3-7 percent fewer, w1 and ns 40-60 percent fewer.
- ns energy lower than the partner by 0.32 (O16) and 0.71 MeV (Ca40) with a single Magnus operator; not interpreted here.
- Subspace measure is my own function in `L/tools/cheap_dens.py` (Q1 `subspace_loss.py` compares two densities by principal angles, not occupation in the partner's density, so it did not fit; its `read_obdm` and `top_vecs` from `compare_obdm.py` are reused).

## Done-when check
- Script runs: yes. Selftest (`--selftest`, partner with itself): every difference 0 (`L/data/cheap_dens_selftest.md`).
- Spot grep: O16 eta3 out.txt Core Energy -126.886441 and flow last energy -126.886440676, trace Z 7.9999999957; Ca40 ns Core Energy -342.735244, flow -342.735243530, trace Z 20.0000000000. All agree with the csv.

## Files
`L/tools/cheap_dens.py`, `L/data/cheap_dens.csv`, `L/data/cheap_dens.md`, `L/data/cheap_dens_selftest.{csv,md}`. Not committed.

## Notes
- The e_dens 10 runs can be added with `--pairs <variant_dir>:<partner_dir>`; with explicit pairs the output overwrites cheap_dens.* unless `--out-prefix` is given.
