#!/usr/bin/env python3
"""Summaries for the report: probe waits per (qos, node type, size, request, time-min),
and the sampling table per sample (pending/running/idle per node type)."""
import os, sys, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qcommon import *

def q(v, p):
    v = sorted(v)
    if not v: return ""
    return round(v[min(len(v) - 1, int(round(p * (len(v) - 1))))], 1)

def main():
    pr = read_csv(os.path.join(DATA, "probes.csv"))
    g = {}
    for r in pr:
        if r["outcome"] in ("test_only", "rejected", "skipped_cap"): continue
        k = (r["qos_requested"], r["node_type"], r["size"], r["req_min"], r["timemin_min"])
        d = g.setdefault(k, {"w": [], "n": 0, "wait6h": 0, "pend": 0, "lim": set()})
        d["n"] += 1
        if r["wait_min"] != "":
            d["w"].append(float(r["wait_min"]))
            if r["granted_limit"]: d["lim"].add(r["granted_limit"])
        elif r["outcome"].startswith("still_waiting"): d["wait6h"] += 1
        elif r["outcome"] == "pending": d["pend"] += 1
    rows = []
    for k, d in sorted(g.items(), key=lambda x: (x[0][1], x[0][0], x[0][2], int(x[0][3]), x[0][4])):
        rows.append(list(k) + [d["n"], len(d["w"]), d["wait6h"], d["pend"], q(d["w"], 0.5), q(d["w"], 0.9),
                               max(d["w"]) if d["w"] else "", ";".join(sorted(d["lim"]))])
    with open(os.path.join(DATA, "probe_summary.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["qos", "node_type", "size", "req_min", "timemin_min", "probes", "started", "cancelled_after_6h",
                    "still_pending", "median_wait_min", "p90_wait_min", "max_wait_min", "granted_limits"])
        w.writerows(rows)
    # estimate-only probes
    est = [r for r in pr if r["outcome"] == "test_only"]
    with open(os.path.join(DATA, "estimate_only.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["round", "qos", "node_type", "size", "req_min", "timemin_min", "hours_to_maint", "testonly_start_utc"])
        for r in est:
            w.writerow([r["round"], r["qos_requested"], r["node_type"], r["size"], r["req_min"], r["timemin_min"],
                        r["hours_to_maint_at_submit"], r["testonly_start_utc"]])
    print(len(rows), "probe groups;", len(est), "estimate-only rows")

if __name__ == "__main__":
    main()
