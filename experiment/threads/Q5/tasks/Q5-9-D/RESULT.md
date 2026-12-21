# Q5-9-D result

Set b6 is prepared and nothing was submitted: `gen_b6.py` wrote 8 run directories and `all.sh` under `/pscratch/sd/h/heinzm/nat-study/runs/Q5/b6`. `bash -n all.sh` passes (measured), no directory has an `rc` (measured), and every input file named in an args.txt that must exist beforehand exists (measured).

## Files
- Generator: `/pscratch/sd/h/heinzm/nat-study/threads/Q5/lead/experiment/threads/Q5/tools/gen_b6.py`
- Job script: `/pscratch/sd/h/heinzm/nat-study/runs/Q5/b6/all.sh`. Order: d2 ca40, d2 o16, partners es6 (ca40, o16), readers B6h ca40 es6, ca40 es8, o16 es6, o16 es8. `xargs -P 4`.
- Source for all args: `/pscratch/sd/h/heinzm/nat-study/runs/Q5/onerun/nnlosat_<o16|ca40>_B5h_eb14_tb10_es8_w1/args.txt`. Word-by-word comparison was made by script (measured).

## Differences from the source args (T = runs/Q5/b6, O = runs/Q5/onerun)
- 2 densities `d2_nnlosat_<n>_B5h_eb14_ed10_w1`: `emax_imsrg` 8 to 10; `intfile` and `flowfile` renamed to the run name and `.flow`; added `compute_obdm=true`, `omega_norm_max=1.0`, `write_omega=true`. NAT_density_file and NAT_density_transform stay as the onerun density.
- 2 partners `nnlosat_<n>_B5h_eb14_tb10_es6_w1`: `emax_imsrg` 8 to 6; `intfile` and `flowfile` renamed. Nothing else.
- 4 readers `nnlosat_<n>_B6h_eb14_tb10_es<6|8>_w1`: `emax_imsrg` 6 (es6) or 8 (es8, unchanged); `NAT_density_file` becomes `T/<d2>/<d2>_Rank0_OBDM.dat`; `NAT_density_transform` becomes `T/<d2>/<d2>_Rank0C.mat`; `intfile` and `flowfile` renamed.
- All other tokens are identical to the source (NAT_density_basis=transform, NAT_density_emax=14, use_HF_reference_in_NAT, matrix elements).

## Checks
- Files existing now: the onerun OBDM.dat and C.mat for o16 and ca40, and the matrix elements (me2j and 3bme paths); no MISSING reported (measured).
- Files produced by the d2 runs (the readers' inputs under T) do not exist yet, as intended. `one()` waits for them.
- The all.sh header comment names gen_b6.py. `one()`, the build check and the exports are the same as the onerun script, with the path replaced (measured by reading).

## Notes
- The task text writes the nuclei as 16O and 40Ca; run names use o16 and ca40, as in onerun.
- The d2 densities read the onerun density (outside T), so they do not wait for anything. Only the readers wait for the d2 runs.
