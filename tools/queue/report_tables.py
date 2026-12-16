#!/usr/bin/env python3
"""Generate the markdown tables of REPORT.md from data/*.csv.
Each table replaces the text between '<!-- auto:NAME -->' and '<!-- /auto:NAME -->' in REPORT.md."""
import os, sys, re, csv, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qcommon import DATA, REPO, read_csv

REPORT = os.path.join(REPO, "experiment/prep/queue/REPORT.md")

def q(v, p):
    v = sorted(v)
    if not v: return None
    return v[min(len(v) - 1, int(round(p * (len(v) - 1))))]

def fmt(x):
    if x is None or x == "": return "-"
    x = float(x)
    if x < 10: return "%.1f" % x
    return "%.0f" % x

def md(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)

def probes():
    return [r for r in read_csv(os.path.join(DATA, "probes.csv"))
            if r["outcome"] not in ("test_only", "rejected", "skipped_cap")]

def cell_stats(pr, qos, nt, size, reqs, tm=("",)):
    w, pend, cancel, n = [], 0, 0, 0
    for r in pr:
        if r["qos_requested"] == qos and r["node_type"] == nt and r["size"] == size \
                and r["req_min"] in reqs and r["timemin_min"] in tm:
            n += 1
            if r["wait_min"] != "": w.append(float(r["wait_min"]))
            elif r["outcome"].startswith("still_waiting"): cancel += 1
            else: pend += 1
    # unstarted probes count as waits of at least their current age: report them separately
    return n, w, pend, cancel

def hist():
    h = {}
    for r in read_csv(os.path.join(DATA, "history_waits.csv")):
        h[(r["period"], r["qos"], r["node_type"], r["size"], r["time_limit"])] = r
    return h

def hcell(h, period, qos, nt, size, tl):
    r = h.get((period, qos, nt, size, tl))
    if not r: return "-"
    return "%s (%s)" % (fmt(r["median_of_user_medians_min"]), fmt(r["p90_of_user_medians_min"]))

RECIPE_CELLS = [
    # label, probe (qos, nt, size, reqs, tm), history (qos, nt, size, tl)
    ("S | CPU shared, 32 cores, <=1 h", ("shared", "cpu", "shared", ("10", "60")), ("shared", "cpu", "shared_le32cores", "<=30m")),
    ("S | CPU full node bundle (16 runs), <=1 h", ("regular", "cpu", "node", ("10", "60")), ("regular", "cpu", "node", "<=30m")),
    ("S | GPU shared (1 GPU, 32 threads), <=1 h", ("shared", "gpu", "shared", ("10", "60")), ("shared", "gpu", "shared", "<=30m")),
    ("M | CPU full node, 6-12 h", ("regular", "cpu", "node", ("360", "720")), ("regular", "cpu", "node", "2h-8h")),
    ("M | GPU full node, 6-12 h", ("regular", "gpu", "node", ("360", "720")), ("regular", "gpu", "node", "2h-8h")),
    ("M | CPU preempt node, 6-12 h", ("preempt", "cpu", "node", ("360", "720")), ("preempt", "cpu", "node", "2h-8h")),
    ("L | CPU full node, 24-48 h", None, ("regular", "cpu", "node", "24h-48h")),
    ("L | GPU full node, 24-48 h", None, ("regular", "gpu", "node", "24h-48h")),
]

def t_recipe():
    pr, h = probes(), hist()
    rows = []
    for label, pc, hc in RECIPE_CELLS:
        cls, what = label.split(" | ")
        if pc:
            n, w, pend, cancel = cell_stats(pr, *pc, tm=("",))
            ps = "%s / %s" % (fmt(q(w, .5)), fmt(q(w, .9))) if w else "-"
            extra = "%d of %d started" % (len(w), n) + (", %d cancelled at 6 h" % cancel if cancel else "") \
                + (", %d pending" % pend if pend else "")
        else:
            ps, extra = "not probed", "estimate only"
        rows.append([cls, what, ps, extra,
                     hcell(h, "normal_2026-12-01..12", *hc),
                     hcell(h, "holiday_2025-12-18..28", *hc),
                     hcell(h, "post_maint_48h_2026-11-11", *hc)])
    return md(["class", "submission", "probes: median / p90 wait (min)", "probe count",
               "Dec 1-12 2026: median (p90) of per-user median wait, min",
               "Dec 18-28 2025 holidays: same", "48 h after Nov 11 maintenance: same"], rows)

def t_probe_summary():
    rows = []
    for r in read_csv(os.path.join(DATA, "probe_summary.csv")):
        rows.append([r["node_type"], r["qos"], r["size"], r["req_min"], r["timemin_min"] or "-", r["probes"],
                     r["started"], r["cancelled_after_6h"], r["still_pending"], fmt(r["median_wait_min"]),
                     fmt(r["p90_wait_min"]), fmt(r["max_wait_min"]), r["granted_limits"] or "-"])
    return md(["node", "qos", "size", "request (min)", "--time-min (min)", "probes", "started", "cancelled at 6 h",
               "pending", "median wait", "p90 wait", "max wait", "granted limits"], rows)

def t_rounds():
    pr = probes()
    rounds = sorted(set(r["round"] for r in pr))
    cells = [("cpu", "regular", "node"), ("cpu", "shared", "shared"), ("cpu", "preempt", "node"),
             ("gpu", "regular", "node"), ("gpu", "shared", "shared"), ("gpu", "preempt", "node")]
    rows = []
    for rd in rounds:
        rr = [r for r in pr if r["round"] == rd]
        htm = rr[0]["hours_to_maint_at_submit"]
        row = [rd, fmt(htm)]
        for nt, qos, size in cells:
            sel = [r for r in rr if r["node_type"] == nt and r["qos_requested"] == qos and r["size"] == size]
            w = [float(r["wait_min"]) for r in sel if r["wait_min"] != ""]
            row.append("%s (%d/%d)" % (fmt(statistics.median(w)) if w else "-", len(w), len(sel)) if sel else "-")
        rows.append(row)
    return md(["round", "h to maintenance"] + ["%s %s median wait (started/submitted)" % (n, q_) for n, q_, s in cells], rows)

def t_bundling():
    rows = []
    for r in read_csv(os.path.join(DATA, "bundling.csv")):
        rows.append([r["tag"], r["mode"], r["jobs"], r["submit_utc"], fmt(r["wait_first_start_min"]),
                     fmt(r["wait_last_start_min"]), fmt(r["turnaround_min"]), r["runs_finished"], r["runs_failed"],
                     fmt(r["median_run_min"]), r["charged_node_hours"], r["status"]])
    return md(["tag", "mode", "jobs", "submit (UTC)", "first start wait", "last start wait", "turnaround (min)",
               "runs ok", "runs failed", "median run (min)", "charged node-h", "status"], rows)

def t_sampling():
    s = read_csv(os.path.join(DATA, "sampling.csv"))
    g = {}
    for r in s:
        if r["kind"] == "nodes" and r["state"] == "idle":
            g.setdefault(("idle nodes", r["qos_or_partition"]), []).append(int(r["nodes"] or 0))
        if r["kind"] == "jobs" and r["state"] in ("PENDING",) and r["qos_or_partition"] in (
                "regular_1", "shared", "preempt", "gpu_regular", "gpu_shared", "gpu_preempt"):
            g.setdefault(("pending jobs", r["qos_or_partition"]), []).append(int(r["jobs"] or 0))
            g.setdefault(("pending nodes", r["qos_or_partition"]), []).append(int(r["nodes"] or 0))
    rows = [[k[0], k[1], len(v), min(v), int(statistics.median(v)), max(v)] for k, v in sorted(g.items())]
    n = len(set(r["utc"] for r in s))
    return ("%d samples, %s to %s.\n\n" % (n, s[0]["utc"], s[-1]["utc"])) + \
        md(["quantity", "qos / partition", "samples", "min", "median", "max"], rows)

def t_ledger():
    tot = {r["node_type"]: r["charge_node_hours"] for r in read_csv(os.path.join(DATA, "ledger.csv")) if r["jobid"] == "TOTAL"}
    c, g = float(tot.get("cpu", 0)), float(tot.get("gpu", 0))
    return "CPU (m5410): %.1f node-hours; GPU (m5410_g): %.1f node-hours; total %.1f of the 2,000 budget." % (c, g, c + g)

TABLES = {"recipe": t_recipe, "probe_summary": t_probe_summary, "rounds": t_rounds, "bundling": t_bundling,
          "sampling": t_sampling, "ledger": t_ledger}

def main():
    txt = open(REPORT).read()
    for name, fn in TABLES.items():
        pat = re.compile(r"(<!-- auto:%s -->\n).*?(<!-- /auto:%s -->)" % (name, name), re.S)
        if pat.search(txt):
            body = fn()
            txt = pat.sub(lambda m: m.group(1) + body + "\n" + m.group(2), txt)
    open(REPORT, "w").write(txt)
    print("report tables updated")

if __name__ == "__main__":
    main()
