#!/usr/bin/env python3
"""Collect g222 benchmark output (comm222 CPU library vs GPU port) into two CSVs.
Usage: collect_g222.py <runs_root> <out_dir>  -> g222_kernels.csv, basis_sizes.csv
"""
import csv, glob, os, re, sys
root, outdir = sys.argv[1], sys.argv[2]
def kv(line):
    return dict(x.split("=", 1) for x in line.split() if "=" in x)
stats, kern, flat = {}, {}, {}
for f in sorted(glob.glob(os.path.join(root, "*", "g222*", "out.txt"))):
    job = f.split(os.sep)[-3]
    cpu = gpu = chk = cf = ckf = None
    for l in open(f, errors="replace"):
        l = l.split(" ", 1)[1] if l[:1].isdigit() else l
        if l.startswith("STATS"): s = kv(l); stats[int(s["emax"])] = s
        elif l.startswith("CPU emax"): cpu = kv(l)
        elif l.startswith("GPU emax"): gpu = kv(l)
        elif l.startswith("CPUFLAT"): cf = kv(l)
        elif l.startswith("CHECKFLAT"): ckf = kv(l); ckf["result"] = l.split()[-1]
        elif l.startswith("CHECK"): chk = kv(l); chk["result"] = l.split()[-1]
    if cpu and cf and ckf:
        e = int(cf["emax"]); c = float(cpu["comm222_phss"]) + float(cpu["comm222_pp_hhss"])
        flat[e] = dict(emax=e, job=job, threads=cf["threads"], lib_comm222_phss_s=cpu["comm222_phss"], lib_comm222_pp_hhss_s=cpu["comm222_pp_hhss"],
            lib_comm222_s=round(c, 4), flat_pandya_fwd_s=cf["fwd"], flat_zbar_gemm_s=cf["zbar_gemm"], flat_zbar_sym_s=cf["zbar_sym"],
            flat_inv_pandya_s=cf["inv"], flat_pphh_s=cf["pphh"], flat_comm222_s=cf["total"], speedup_flat_vs_lib=round(c/float(cf["total"]), 2),
            rel_diff=ckf["rel"], check=ckf["result"])
    if cpu and gpu and chk:
        e = int(cpu["emax"])
        c = float(cpu["comm222_phss"]) + float(cpu["comm222_pp_hhss"])
        g = float(gpu["total"]); x = float(gpu["h2d_xy"]) + float(gpu["d2h_z"])
        kern[e] = dict(emax=e, job=job, cpu_threads=cpu["threads"], cpu_comm222_phss_s=cpu["comm222_phss"],
            cpu_comm222_pp_hhss_s=cpu["comm222_pp_hhss"], cpu_comm122ss_s=cpu["comm122ss"], cpu_comm222_s=round(c, 4),
            gpu_pandya_fwd_s=gpu["fwd"], gpu_zbar_gemm_s=gpu["zbar_gemm"], gpu_zbar_sym_s=gpu["zbar_sym"],
            gpu_inv_pandya_s=gpu["inv"], gpu_pphh_s=gpu["pphh"], gpu_comm222_s=gpu["total"],
            pcie_h2d_xy_s=gpu["h2d_xy"], pcie_d2h_z_s=gpu["d2h_z"], gpu_dev_mem_gb=gpu["dev_mem_GB"],
            speedup_resident=round(c / g, 1), speedup_with_copies=round(c / (g + x), 1),
            max_abs_diff=chk["max_abs_diff"], rel_diff=chk["rel"], check=chk["result"])
os.makedirs(outdir, exist_ok=True)
with open(os.path.join(outdir, "g222_kernels.csv"), "w", newline="") as fh:
    rows = [kern[e] for e in sorted(kern)]
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
with open(os.path.join(outdir, "basis_sizes.csv"), "w", newline="") as fh:
    keys = ["emax","norb","nkets_global","nch","maxN","maxNcc","op2b_GB","zbar_GB","xb_GB","b_GB","sixj_GB","sum_nph",
            "flops_pphh_cpu","flops_zbar","inv_elems","inv_terms","fwd_elems"]
    w = csv.writer(fh); w.writerow(keys)
    for e in sorted(stats): w.writerow([stats[e][k] for k in keys])
with open(os.path.join(outdir, "g222_cpuflat.csv"), "w", newline="") as fh:
    rows = [flat[e] for e in sorted(flat)]
    if rows:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("flat:", sorted(flat))
print("emax:", sorted(kern), "stats:", sorted(stats))
