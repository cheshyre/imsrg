# Cost per run, EM1.8/2.0, node-hours (derived: wall time x share of a node; sources: data/density_costs.csv, data/nat_costs.csv)

Node-hours = wall time x share of a node taken by one run. The share depends on the layout, so each number carries its layout. Layouts: cpu-AxB = A runs side by side on one CPU node, B threads each (share 1/A); gpu-shared-AxB = A runs on one shared GPU node, B threads each (share 0.25/A).

| Nucleus | HF density e_dens 8: CPU | e_dens 8: GPU | e_dens 10: CPU | e_dens 10: GPU | e_dens 12: CPU | e_dens 12: GPU | B2 density 14->8 (CPU) | B2 density 14->10 (CPU) | NAT run 14->8 | NAT run 14->10 | NAT run 14->12 | NAT run 14->8, density from file (b45, B5h) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 16O | 0.045 (cpu-16x8) | 0.021 (gpu-shared-4x4) | 0.590 (cpu-8x16) | 0.337 (gpu-shared-1x16) | 9.124 (cpu-2x64) | none | 0.318 (cpu-4x32) | 0.722 (cpu-8x16) | 0.239 (cpu-4x32) | 0.298 (cpu-4x32) | 0.507 (cpu-4x32, B1) | 0.184 (cpu-4x32) |
| 40Ca | 0.081 (cpu-16x8) | 0.033 (gpu-shared-4x4) | 1.069 (cpu-8x16) | none | 17.035 (cpu-2x64) | none | 0.430 (cpu-4x32) | 1.236 (cpu-8x16) | 0.285 (cpu-4x32) | 0.357 (cpu-4x32) | 0.606 (cpu-4x32) | 0.213 (cpu-4x32) |
| 48Ca | 0.099 (cpu-16x8) | 0.034 (gpu-shared-4x4) | 1.139 (cpu-8x16) | none | none | 6.734 (gpu_shared 64c 2 GPUs) | 0.447 (cpu-4x32) | 1.322 (cpu-8x16) | 0.298 (cpu-4x32) | 0.373 (cpu-4x32) | 1.006 (cpu-2x64) | 0.219 (cpu-4x32) |

Notes on the table.
- HF density columns are runs with basis HF, e_big = e_dens (sets b0e8sb, d8gpu, d10, hard10gpu, d12, d12ca48 in density_costs.csv). B2 density columns are the "NAT, B2, e_big 14" rows (sets d8cpu, d10) and include the density at e_dens 8 or 10 inside a 14 basis. NAT-run columns and the b45 column are from nat_costs.csv, B2 (MP2 density) except where marked; e_small = 8, 10, 12.
- The 16O 14->12 entry is B1; no B2 run exists there. The 40Ca and 16O NAT runs at e_small 8/10 are h1nat B2; 48Ca is h4 B2; 14->12 for 40Ca/48Ca is nat12 (40Ca B2) and h4e12 (48Ca B2, cpu-2x64).
- b45 column: B5h, e_small 8 (density read from a file). B4 and B5f at e_small 8 cost 0.183 to 0.219 across the three nuclei, same layout cpu-4x32. These are 0.02 to 0.08 node-hours below the MP2-density NAT runs at e_small 8 in the same layout (wall times in nat_costs.csv); the cause is not investigated.
- Slot of 48Ca at e_dens 12 on GPU (set d12ca48): the job asked for 64 CPUs and 2 GPUs, so the share is 0.5 of a GPU node (6.734 node-hours, set by hand in the tool, because the job script has no layout header). The slot was chosen for memory (57 GiB peak, measured in time.txt); if the run uses only one GPU, the share would be 0.25 of a node (3.367 node-hours, derived).
- GPU cells at e_dens 10 and 12 are not comparable per run with e_dens 8 GPU: the shares differ (0.0625, 0.25, 0.5).
- Other interactions (NNLOsat, DN2LOGO394, EM2020, EM2220) are in the CSV files, not in this table.
