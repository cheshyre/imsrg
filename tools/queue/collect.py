#!/usr/bin/env python3
"""Collect accounting for all prep-q- jobs: probe table, ledger, 6-hour cancellation.

Writes data/probes.csv (one row per submitted or estimate-only probe) and
data/ledger.csv (every prep-q- job with its estimated charge in node-hours).
Cancels our probes that have waited 6 hours, and at the end of the window
cancels every probe that is still pending.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qcommon import *

FIELDS = ["JobID", "JobName", "Account", "QOS", "Partition", "State", "Submit", "Eligible", "Start", "End",
          "Timelimit", "ElapsedRaw", "NNodes", "AllocTRES", "Reason", "Constraints"]

def utc(local):
    if not local or local in ("Unknown", "None") or local.startswith("N/A"):
        return ""
    return local[:19] + "Z"          # TZ=UTC is set in qcommon

def parse_tres(s):
    d = {}
    for kv in s.split(","):
        if "=" in kv:
            k, v = kv.split("=", 1); d[k] = v
    return d

def mem_gb(v):
    if not v: return 0.0
    u = v[-1]; x = float(v[:-1]) if u in "KMGT" else float(v)
    return x * {"K": 1e-6, "M": 1e-3, "G": 1.0, "T": 1e3}.get(u, 1e-9)

def charge(row):
    """Estimated NERSC charge in node-hours (docs: QOS limits and charges)."""
    el = float(row["ElapsedRaw"] or 0) / 3600.0
    if el <= 0: return 0.0, 0.0
    gpu = "gpu" in row["Partition"] or row["Account"].endswith("_g")
    tres = parse_tres(row["AllocTRES"])
    nodes = float(row["NNodes"] or 0)
    q = row["QOS"]
    if "shared" in q:
        if gpu:
            frac = float(tres.get("gres/gpu", 1)) / 4.0
        else:
            frac = max(float(tres.get("cpu", 0)) / 256.0, mem_gb(tres.get("mem", "0")) / 512.0)
        return round(el * frac, 4), round(frac, 4)
    if q in ("cron", "workflow", "xfer", "overrun", "shared_overrun"):
        return 0.0, nodes
    if "debug_preempt" in q:
        return round(el * nodes * (0.25 if gpu else 0.5), 4), nodes
    if "preempt" in q:
        el2 = max(el, 2.0)
        f = 0.25 if gpu else 0.5
        return round(nodes * (min(el2, 2.0) + f * max(el2 - 2.0, 0)), 4), nodes
    return round(el * nodes, 4), nodes

def main():
    rc, out = run(["sacct", "-X", "-n", "-P", "--user", os.environ.get("USER", "heinzm"), "-S", WINDOW_START,
                   "--format=" + ",".join(FIELDS)], timeout=300)
    acct = {}
    for line in out.splitlines():
        p = line.split("|")
        if len(p) != len(FIELDS): continue
        r = dict(zip(FIELDS, p))
        if r["JobName"].startswith(PREFIX):
            acct[r["JobID"]] = r
    # ledger
    lrows = []
    total = {"cpu": 0.0, "gpu": 0.0}
    for jid, r in sorted(acct.items()):
        c, frac = charge(r)
        nt = "gpu" if ("gpu" in r["Partition"] or r["Account"].endswith("_g")) else "cpu"
        total[nt] += c
        lrows.append([jid, r["JobName"], r["Account"], r["QOS"], nt, r["State"], utc(r["Start"]), utc(r["End"]),
                      r["ElapsedRaw"], r["NNodes"], frac, c])
    path = os.path.join(DATA, "ledger.csv")
    with open(path + ".tmp", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["jobid", "name", "account", "qos", "node_type", "state", "start_utc", "end_utc", "elapsed_s",
                    "nodes", "node_fraction", "charge_node_hours"])
        w.writerows(lrows)
        w.writerow(["TOTAL", "", "", "", "cpu", "", "", "", "", "", "", round(total["cpu"], 3)])
        w.writerow(["TOTAL", "", "", "", "gpu", "", "", "", "", "", "", round(total["gpu"], 3)])
    os.replace(path + ".tmp", path)
    # probe table
    sub = read_csv(os.path.join(DATA, "probes_submitted.csv"))
    cancels = read_csv(os.path.join(DATA, "probe_cancels.csv"))
    cancelled = {c["jobid"]: c for c in cancels}
    prows = []
    tnow = now()
    to_cancel = []
    for s in sub:
        r = acct.get(s["jobid"], {})
        st, sta, en = r.get("State", ""), utc(r.get("Start", "")), utc(r.get("End", ""))
        submit = utc(r.get("Submit", "")) or s["submit_utc"]
        wait = ""
        if sta:
            wait = round((datetime.datetime.strptime(sta, "%Y-%m-%dT%H:%M:%SZ") -
                          datetime.datetime.strptime(submit, "%Y-%m-%dT%H:%M:%SZ")).total_seconds() / 60.0, 2)
        outcome = s["mode"]
        if s["mode"] == "submitted":
            if sta: outcome = "started"
            elif s["jobid"] in cancelled: outcome = cancelled[s["jobid"]]["why"]
            elif st == "PENDING": outcome = "pending"
            else: outcome = st.lower()
            if st == "PENDING" and s["jobid"]:
                age_h = (tnow - datetime.datetime.strptime(submit, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)).total_seconds() / 3600
                if age_h >= 6.0:
                    to_cancel.append((s["jobid"], s["name"], "still_waiting_6h"))
                elif tnow >= END:
                    to_cancel.append((s["jobid"], s["name"], "still_waiting_window_end"))
        hs = s["hours_to_maint"]
        prows.append([s["round"], s["name"], s["jobid"], s["qos"], r.get("QOS", ""), r.get("Partition", ""),
                      s["node_type"], s["size"], s["req_min"], s["timemin_min"], r.get("Timelimit", ""),
                      submit, sta, en, wait, hs, outcome, s["testonly_start_utc"], s["message"]])
    path = os.path.join(DATA, "probes.csv")
    with open(path + ".tmp", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["round", "name", "jobid", "qos_requested", "qos_slurm", "partition", "node_type", "size",
                    "req_min", "timemin_min", "granted_limit", "submit_utc", "start_utc", "end_utc", "wait_min",
                    "hours_to_maint_at_submit", "outcome", "testonly_start_utc", "message"])
        w.writerows(prows)
    os.replace(path + ".tmp", path)
    for jid, name, why in to_cancel:
        assert name.startswith(PREFIX)
        rc, out = run(["scancel", "-n", name, jid])   # -n: only if the name matches too
        append_csv(os.path.join(DATA, "probe_cancels.csv"), ["jobid", "name", "why", "utc", "hours_to_maint", "rc"],
                   [[jid, name, why, iso(now()), hours_to_maint(), rc]])
    print("ledger cpu %.3f gpu %.3f node-hours; probes %d; cancelled %d" % (total["cpu"], total["gpu"], len(prows), len(to_cancel)))

if __name__ == "__main__":
    main()
