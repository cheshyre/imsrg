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
