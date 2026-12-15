#!/usr/bin/env python3
"""Summarise a bundling test: per mode, submit -> last end turnaround, wait to first start,
per-run wall time (from run.info), failures, and charged node-hours (collect.charge).
Usage: bundle_report.py <tag> [<tag> ...]  -> appends/rewrites data/bundling.csv"""
import os, sys, glob, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qcommon import *
import collect

def t(s): return datetime.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S")

def main(tags):
    rc, out = run(["sacct", "-X", "-n", "-P", "-S", WINDOW_START, "--format=" + ",".join(collect.FIELDS)], timeout=300)
    jobs = [dict(zip(collect.FIELDS, l.split("|"))) for l in out.splitlines() if len(l.split("|")) == len(collect.FIELDS)]
    rows = []
    for tag in tags:
        for mode in ("shared", "array", "node", "gshared", "garray", "gnode"):
            js = [j for j in jobs if j["JobName"] == "prep-q-bund-%s-%s" % (tag, mode)]
            if not js: continue
            subs = [t(j["Submit"]) for j in js]
            starts = [t(j["Start"]) for j in js if j["Start"][:2] == "20"]
            ends = [t(j["End"]) for j in js if j["End"][:2] == "20"]
            done = all(j["State"] not in ("PENDING", "RUNNING") for j in js)
            nh = sum(collect.charge(j)[0] for j in js)
            rd = "/pscratch/sd/h/heinzm/nat-prep/queue/bundle/%s/%s" % (tag, mode)
            walls, fails = [], 0
            for f in sorted(glob.glob(rd + "/run*/run.info")):
                L = open(f).read().split()
                if "end" in L:
                    s = t(L[L.index("start") + 1]); e = t(L[L.index("end") + 1]); walls.append((e - s).total_seconds() / 60)
                    if L[L.index("rc") + 1] != "0": fails += 1
            rows.append([tag, mode, len(js), min(subs).strftime("%FT%TZ"),
                         round((min(starts) - min(subs)).total_seconds() / 60, 1) if starts else "",
                         round((max(starts) - min(subs)).total_seconds() / 60, 1) if starts else "",
                         round((max(ends) - min(subs)).total_seconds() / 60, 1) if (ends and done) else "",
                         len(walls), fails, round(statistics.median(walls), 1) if walls else "",
                         round(max(walls), 1) if walls else "", round(nh, 3), "done" if done else "running"])
    path = os.path.join(DATA, "bundling.csv")
    old = [r for r in read_csv(path) if r["tag"] not in tags]
    hdr = ["tag", "mode", "jobs", "submit_utc", "wait_first_start_min", "wait_last_start_min", "turnaround_min",
           "runs_finished", "runs_failed", "median_run_min", "max_run_min", "charged_node_hours", "status"]
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(hdr)
        for r in old: w.writerow([r[h] for h in hdr])
        w.writerows(rows)
    for r in rows: print(r)

if __name__ == "__main__":
    main(sys.argv[1:])
