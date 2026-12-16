#!/usr/bin/env python3
"""Collect GPU-prep runs into one CSV row per run.
Usage: collect.py [runs_root] > experiment/prep/gpu/data/runs.csv
Reads <runs_root>/<jobid>/<tag>/{cmdline,env.txt,out.txt,err.txt,gpumon.csv} and <jobid>/results.txt.
"""
import csv, glob, os, re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "/pscratch/sd/h/heinzm/nat-prep/gpu/runs"
EXCLUDE = {  # (job, tag): reason
    ("63250257", "nv_em_e8_gs_t16"): "NVBLAS without visible GPU: wrong result",
    ("63250257", "nv_check"): "NVBLAS without visible GPU",
    ("63250257", "nv_em_e6_gs_t16"): "NVBLAS without visible GPU",
    ("63250257", "nv_em_e6_gs_t64"): "NVBLAS without visible GPU",
}
CC_INTERPOSER_JOBS = {"63246325", "63247763", "63250254", "63250255", "63250258"}

def kv(cmd):
    d = {}
    for tok in cmd.split():
        if "=" in tok:
            k, v = tok.split("=", 1); d[k] = v
    return d

rows = []
def gpus_of(config, env):
    if "NVBLAS" in config: return "1" if "1gpu" in config else "4"
    m = re.search(r"^IMSRG_GPU_NDEV=(\d+)", env, re.M)
    if m: return m.group(1)
    return "4" if "IMSRG_GPU" in env else "0"
for res in sorted(glob.glob(os.path.join(root, "*", "results.txt"))):
    job = os.path.basename(os.path.dirname(res))
    seen = {}
    for line in open(res):
        f = line.split()
        if not f: continue
        seen[f[0]] = dict(x.split("=", 1) for x in f[1:] if "=" in x)
    for tag, r in seen.items():
        d = os.path.join(root, job, tag)
        if not os.path.isdir(d) or tag.startswith("g222"): continue  # g222 benchmark: see collect_g222.py
        cmd = open(os.path.join(d, "cmdline")).read().strip()
        env = open(os.path.join(d, "env.txt")).read() if os.path.exists(os.path.join(d, "env.txt")) else ""
        p = kv(cmd)
        binary = cmd.split()[0]
        build = os.path.basename(os.path.dirname(binary))
        pre = ""
        m = re.search(r"^PRELOAD=(.*)$", env, re.M)
        if m: pre = m.group(1)
        perf = os.path.exists(os.path.join(d, "perf.data"))
        if "nvblas" in pre:
            nvconf = re.search(r"^NVBLAS_CONFIG_FILE=(.*)$", env, re.M)
            config = "NVBLAS-" + ("1gpu" if nvconf and "nvblas1" in nvconf.group(1) else "4gpu")
        elif "gemmcount" in pre:
            config = "cpu+dgemm-counter" + ("(cc-built;distorted)" if job in CC_INTERPOSER_JOBS else "")
        else:
            config = "cpu"
        if perf: config += "+perf"
        if "pack" in tag: config += "-packed"
        if build in ("gpu", "gpu2"):
            config = ("comm222-offload" if build == "gpu" else "comm122+comm222-offload") + ("-packed" if "pack" in tag else "")
        out = open(os.path.join(d, "out.txt"), errors="replace").read().splitlines()
        def ts(pat):
            for l in out:
                if pat in l:
                    try: return int(l.split()[0])
                    except ValueError: return None
            return None
        t0 = None
        for l in out:
            try: t0 = int(l.split()[0]); break
            except (ValueError, IndexError): pass
        t_core = ts("Core Energy")
        t_obdm0 = ts("Computing one-body density matrix")
        t_obdm1 = ts("OBDM_trace_Z")
        t_r2a = ts("0: R2_p1"); t_r2b = ts("1: R2_n1")
        nobdm = None
        for l in out:
            mm = re.search(r"density matrix: (\d+) operator", l)
            if mm: nobdm = int(mm.group(1))
        core = None
        for l in out:
            mm = re.search(r"Core Energy = (\S+)", l)
            if mm: core = mm.group(1)
        nsteps = 0; steps = []
        for l in out:
            f = l.split()
            if len(f) > 3 and f[1].isdigit() and re.match(r"^-?\d+\.\d+$", f[2] if len(f) > 2 else ""):
                nsteps = int(f[1]); steps.append((int(f[1]), int(f[0])))
        # flow rate from step 1 to the last step of the ground-state flow (before "Core Energy" if present)
        gsteps = [s for s in steps if (t_core is None or s[1] <= t_core)]
        sps = round((gsteps[-1][1] - gsteps[1][1]) / (gsteps[-1][0] - gsteps[1][0]), 2) if len(gsteps) > 3 and gsteps[-1][0] > gsteps[1][0] else ""
        rows.append(dict(
            job=job, tag=tag, build=build, config=config,
            node=("cpu" if tag.startswith("cpu_") else "gpu"),
            input=("Minnesota" if p.get("2bme") == "Minnesota" else ("EM1.8/2.0 NN-only" if p.get("3bme","none") == "none" else "EM1.8/2.0 NN+3N")),
            nucleus=p.get("reference", ""), emax=p.get("emax", ""), e3max_imsrg=p.get("e3max_imsrg", ""),
            imsrg3=p.get("IMSRG3", "false"), obdm=p.get("compute_obdm", "false"),
            threads=r.get("threads", ""), gpus=("1" if build in ("gpu", "gpu2") else gpus_of(config, env)),
            rc=r.get("rc"), wall_s=r.get("wall_s"), peak_rss_gb=r.get("peak_rss_gb"), gpu_mem_gb=r.get("gpu_mem_gb"),
            gs_s=(t_core - t0) if (t_core and t0) else "", flow_steps=nsteps, s_per_flow_step=sps, core_energy=core or "",
            obdm_n=nobdm or "", obdm_s=(t_obdm1 - t_obdm0) if (t_obdm0 and t_obdm1) else "",
            obdm_per_transf_s=round((t_obdm1 - t_obdm0) / nobdm, 3) if (t_obdm0 and t_obdm1 and nobdm) else "",
            r2_transf_s=(t_r2b - t_r2a) if (t_r2a and t_r2b) else "",
            excluded=EXCLUDE.get((job, tag), "timeout" if r.get("rc") == "124" else ""),
        ))
w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0].keys()))
w.writeheader(); w.writerows(rows)
