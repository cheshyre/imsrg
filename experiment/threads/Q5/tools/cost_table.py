#!/usr/bin/env python3
"""Cost table of IMSRG(2) density runs (Q1 sets) and natural-orbital runs (Q4 h1nat, h4, h4e12)."""
import csv, glob, os, re, sys

W = "/pscratch/sd/h/heinzm/nat-study"
OUT = os.path.join(W, "threads/Q5/lead/experiment/threads/Q5/data")
SETS = ["d8gpu", "d8cpu", "b0e8sb", "hard8gpu_O16", "hard8gpu_Ca40",
        "hard10gpu", "hard10gpuCa", "d10", "d12"]
# extra density sets: (name, set dir, run-dir pattern)
EXTRA = [("d12ca48", os.path.join(W, "runs/Q2/d12ca48"), "Ca48_*")]
# layout text, threads, share of a node: job script has no layout header (64 CPUs + 2 GPUs = 0.5 GPU node)
HAND = {"d12ca48": ("gpu_shared 64c 2 GPUs", "", 0.5)}


def hms(s):
    t = 0.0
    for x in s.strip().split(":"):
        t = t * 60 + float(x)
    return t


def read_time(d):
    wall = rss = None
    try:
        for ln in open(os.path.join(d, "time.txt")):
            if "Elapsed (wall clock)" in ln:
                wall = hms(ln.rsplit(": ", 1)[1])
            elif "Maximum resident set size" in ln:
                rss = int(ln.rsplit(": ", 1)[1]) / 1048576.0  # kB -> GiB
    except OSError:
        pass
    return wall, rss


def share_of(layout):
    """Share of one node taken by one run, from the layout name."""
    m = re.match(r"cpu-(\d+)x(\d+)", layout)
    if m:
        return 1.0 / int(m.group(1))
    m = re.match(r"gpu-shared-(\d+)x(\d+)", layout)
    if m:
        return 0.25 / int(m.group(1))
    return None


def find_job(setdir, rundir):
    for js in sorted(glob.glob(os.path.join(setdir, "job_*.sh"))):
        txt = open(js).read()
        if "cd " + rundir + " " in txt:
            hdr = re.search(r"layout (\S+?)(;|\s|$)", txt)
            line = [l for l in txt.splitlines() if "cd " + rundir + " " in l][0]
            th = re.search(r"OMP_NUM_THREADS=(\d+)", line)
            return (hdr.group(1) if hdr else "", th.group(1) if th else "")
    return "", ""


def read_flow(d):
    rows = []
    fs = glob.glob(os.path.join(d, "*.flow_Rank0"))
    if not fs:
        return rows
    for ln in open(fs[0]):
        p = ln.split()
        if len(p) < 15:
            continue
        try:
            rows.append([float(x) for x in p[:15]])
        except ValueError:
            pass
    return rows


def omega_norm(r):
    return (r[5] ** 2 + r[6] ** 2) ** 0.5


def magnus_counts(rows):
    """cumulative Magnus operator count per row (norm-drop rule) and the total by the code rule."""
    cum, n, prev = [], 1, None
    for r in rows:
        nm = omega_norm(r)
        if prev is not None and prev > 0 and nm < prev * (1 - 1e-3):
            n += 1
        cum.append(n)
        prev = nm
    n2 = 1 + sum(1 for r in rows[:-1] if omega_norm(r) > 0.25)
    return cum, n2


def counters(d):
    ntr = nsc = None
    try:
        for ln in open(os.path.join(d, "out.txt"), errors="replace"):
            m = re.search(r"Computing one-body density matrix: (\d+) operator transformations", ln)
            if m:
                ntr = int(m.group(1))
            m = re.match(r"N_ScalarCommutators:\s+(\d+)", ln)
            if m:
                nsc = int(m.group(1))
    except OSError:
        pass
    return ntr, nsc


def main():
    os.makedirs(OUT, exist_ok=True)
    cols = ["nucleus", "interaction", "basis", "btag", "e_big", "e_dens", "set", "layout", "threads",
            "wall_s", "peak_GiB", "n_transformations", "N_ScalarCommutators", "comm_last_flow_step",
            "flow_steps", "flow_wall_s", "n_magnus_dropRule", "n_magnus_codeRule",
            "share_of_node", "node_hours", "share_kind", "run_dir"]
    rows_out, savings = [], []
    ndirs = 0
    for s, sd, pat in [(x, os.path.join(W, "runs/Q1", x), "*_*") for x in SETS] + EXTRA:
        for d in sorted(glob.glob(os.path.join(sd, pat))):
            if not os.path.isdir(d):
                continue
            ndirs += 1
            try:
                rc = open(os.path.join(d, "rc")).read().strip()
                args = open(os.path.join(d, "args.txt")).read()
            except OSError:
                continue
            if rc != "0" or "compute_obdm=true" not in args:
                continue
            name = os.path.basename(d)
            nuc, inter, btag = name.replace("gpuchk_", "").split("_")[:3]
            basis = re.search(r"basis=(\S+)", args).group(1)
            eb = int(re.search(r"ebig(\d+)", name).group(1))
            ed = int(re.search(r"edens(\d+)", name).group(1))
            layout, th = find_job(sd, d)
            sh = share_of(layout)
            if s in HAND:  # job script has no layout header: set by hand (lead's correction)
                layout, th, sh = HAND[s]
            wall, rss = read_time(d)
            ntr, nsc = counters(d)
            fl = read_flow(d)
            cum, n2 = magnus_counts(fl) if fl else ([], None)
            nh = wall / 3600.0 * sh if (wall is not None and sh) else None
            rows_out.append([nuc, inter, basis, btag, eb, ed, s, layout, th, wall, rss, ntr, nsc,
                             int(fl[-1][11]) if fl else "", len(fl),
                             round(fl[-1][14] - fl[0][14], 1) if fl else "",
                             cum[-1] if cum else "", n2 if n2 is not None else "",
                             sh, nh, "set by hand: 64 CPUs + 2 GPUs asked" if s in HAND else "derived (1/slots of layout)", d])
            if inter == "EM1820" and basis == "HF" and fl and nsc:
                last = fl[-1]
                for thr in (1e-2, 1e-3, 1e-6):
                    k = next((i for i, r in enumerate(fl) if r[9] < thr), None)
                    if k is None:
                        savings.append([nuc, ed, s, layout, thr, "", "", "", "", "", d])
                        continue
                    r = fl[k]
                    savings.append([nuc, ed, s, layout, thr, int(r[0]), int(r[11]), cum[k],
                                    round((r[2] - last[2]) * 1000, 3),
                                    round((last[11] - r[11]) / nsc, 4), d])
    with open(os.path.join(OUT, "density_costs.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(cols); w.writerows(rows_out)
    with open(os.path.join(OUT, "eta_savings.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["nucleus", "e_dens", "set", "layout", "eta_threshold", "step", "commutators_so_far",
                    "magnus_ops_so_far", "E0_minus_final_keV", "share_saved_derived", "run_dir"])
        w.writerows(savings)
    nrows = []
    for d in [x for q in ("h1nat", "h4", "h4e12", "b45", "nat12")
              for x in sorted(glob.glob(os.path.join(W, "runs/Q4", q, "*_*_B*_eb*")))]:
        hd = os.path.dirname(d)
        try:
            rc = open(os.path.join(d, "rc")).read().strip()
        except OSError:
            continue
        if rc != "0":
            continue
        name = os.path.basename(d)
        m = re.match(r"([a-z0-9]+)_([a-z0-9]+)_(B\w+?)_(?:d\d+_)?eb(\d+)_es(\d+)", name)
        if not m:
            continue
        layout, th = find_job(hd, d)
        wall, rss = read_time(d)
        sh = share_of(layout)
        nh = wall / 3600.0 * sh if (wall and sh) else None
        nrows.append([m.group(2), m.group(3), int(m.group(4)), int(m.group(5)), layout, th, wall, rss,
                      sh, nh, d, m.group(1)])
    with open(os.path.join(OUT, "nat_costs.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["nucleus", "btag", "e_big", "e_small", "layout", "threads", "wall_s", "peak_GiB",
                    "share_of_node", "node_hours", "run_dir", "interaction"])
        w.writerows(nrows)
    print("run dirs scanned:", ndirs, "density rows:", len(rows_out), "savings rows:", len(savings),
          "nat rows:", len(nrows))


if __name__ == "__main__":
    main()
