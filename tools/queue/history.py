#!/usr/bin/env python3
"""Normal-operation reference from Slurm accounting (all users, aggregated only).

For each UTC day given, pulls single-node jobs in the QOSes of interest with sacct
(one query per day, 60 s apart), keeps jobs SUBMITTED that day, and stores the raw
rows in scratch (other users' jobs: never committed). aggregate() writes
data/history_waits.csv: count / median / p90 of eligible->start wait per
(period, qos, node type, size, time-limit bucket).
Usage: history.py fetch 2026-12-01 2026-12-02 ... | history.py aggregate
"""
import os, sys, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qcommon import *

RAW = os.path.join(SCRATCH, "history")
QOS = "holiday_cpu,holiday_gpu,regular_1,shared,debug,preempt,gpu_regular,gpu_shared,gpu_debug,gpu_preempt,debug_preempt,overrun,shared_overrun"
F = ["JobID", "User", "QOS", "Partition", "Submit", "Eligible", "Start", "End", "TimelimitRaw", "NNodes", "AllocTRES", "State"]

def fetch(day):
    os.makedirs(RAW, exist_ok=True)
    out_path = os.path.join(RAW, day + ".v2.psv")
    if os.path.exists(out_path):
        return
    d0 = datetime.datetime.strptime(day, "%Y-%m-%d")
    d1 = d0 + datetime.timedelta(days=1)
    rc, out = run(["sacct", "-a", "-X", "-n", "-P", "-q", QOS, "--nnodes=1",
                   "-S", d0.strftime("%Y-%m-%dT00:00:00"), "-E", d1.strftime("%Y-%m-%dT00:00:00"),
                   "-o", ",".join(F)], timeout=1200)
    keep = []
    for line in out.splitlines():
        p = line.split("|")
        if len(p) == len(F) and p[4].startswith(day):
            keep.append(line)
    with open(out_path, "w") as f:
        f.write("\n".join(keep) + "\n")
    print(day, rc, len(keep))

def tbucket(m):
    m = int(m)
    if m <= 30: return "<=30m"
    if m <= 120: return "30m-2h"
    if m <= 480: return "2h-8h"
    if m <= 1440: return "8h-24h"
    return "24h-48h"

def ts(s):
    return datetime.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=UTC)

PERIODS = [  # (label, first day, last day inclusive, optional (start, end) submit filter)
    ("normal_2026-12-01..12", "2026-12-01", "2026-12-12", None),
    ("pre_maint_24h_2026-11-11", "2026-11-10", "2026-11-11", ("2026-11-10T14:00:00", "2026-11-11T14:00:00")),
    ("pre_maint_24h_2026-10-21", "2026-10-20", "2026-10-21", ("2026-10-20T13:00:00", "2026-10-21T13:00:00")),
    ("post_maint_48h_2026-11-11", "2026-11-12", "2026-11-14", ("2026-11-12T06:00:00", "2026-11-14T06:00:00")),
    ("post_maint_48h_2026-10-21", "2026-10-22", "2026-10-24", ("2026-10-22T05:00:00", "2026-10-24T05:00:00")),
    ("holiday_2025-12-18..28", "2025-12-18", "2025-12-28", None),
]

def q(vals, p):
    vals = sorted(vals)
    if not vals: return ""
    k = min(len(vals) - 1, int(round(p * (len(vals) - 1))))
    return round(vals[k], 1)

def aggregate():
    rows = []
    for label, a, b, win in PERIODS:
        groups = {}
        d = datetime.datetime.strptime(a, "%Y-%m-%d")
        while d <= datetime.datetime.strptime(b, "%Y-%m-%d"):
            path = os.path.join(RAW, d.strftime("%Y-%m-%d") + ".v2.psv")
            d += datetime.timedelta(days=1)
            if not os.path.exists(path): continue
            for line in open(path):
                p = line.rstrip("\n").split("|")
                if len(p) != len(F): continue
                r = dict(zip(F, p))
                if win and not (win[0] <= r["Submit"][:19] < win[1]): continue
                if not r["TimelimitRaw"].isdigit(): continue
                nt = "gpu" if "gpu" in r["Partition"] else "cpu"
                q_ = r["QOS"].replace("gpu_", "").replace("regular_1", "regular").replace("holiday_cpu", "holiday").replace("holiday_gpu", "holiday")
                size = "node"
                if "shared" in r["QOS"]:
                    tres = dict(kv.split("=", 1) for kv in r["AllocTRES"].split(",") if "=" in kv)
                    cpus = int(tres.get("cpu", "0") or 0)
                    size = "shared_le32cores" if (nt == "cpu" and 0 < cpus <= 64) else "shared"
                key = (label, q_, nt, size, tbucket(r["TimelimitRaw"]))
                g = groups.setdefault(key, {"w": [], "cens": 0, "n": 0, "u": {}})
                el = r["Eligible"] if r["Eligible"][:2] == "20" else r["Submit"]
                if r["Start"][:2] == "20":
                    wv = (ts(r["Start"]) - ts(el)).total_seconds() / 60.0
                    g["w"].append(wv); g["n"] += 1; g["u"].setdefault(r["User"], []).append(wv)
                elif r["State"].startswith("PENDING"):
                    g["cens"] += 1; g["n"] += 1
                # cancelled before start: dropped (no wait observed)
        for key, g in sorted(groups.items()):
            w = g["w"]
            if g["n"] < 5: continue
            um = [statistics.median(v) for v in g["u"].values()]
            rows.append(list(key) + [g["n"], g["cens"], len(g["u"]), q(w, 0.5), q(w, 0.9), round(sum(1 for x in w if x <= 60) / g["n"], 3),
                                     q(um, 0.5), q(um, 0.9)])
    with open(os.path.join(DATA, "history_waits.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["period", "qos", "node_type", "size", "time_limit", "jobs", "still_pending", "users", "median_wait_min",
                    "p90_wait_min", "frac_started_within_1h", "median_of_user_medians_min", "p90_of_user_medians_min"])
        w.writerows(rows)
    print(len(rows), "groups")

if __name__ == "__main__":
    if sys.argv[1] == "fetch":
        for i, day in enumerate(sys.argv[2:]):
            if i: time.sleep(60)
            fetch(day)
    else:
        aggregate()
