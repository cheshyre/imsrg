#!/usr/bin/env python3
"""Submit one round of queue probes (prep-q-probe-*).

Grid: QOS x node type x requested time x size x (with/without --time-min).
A probe whose requested time (or --time-min) would end after the maintenance
start cannot start, so it is only asked for the scheduler's estimate
(sbatch --test-only) instead of being submitted. 24 h and 48 h requests are
always estimate-only. At most MAX_PENDING of our probes are pending at once.
Usage: probe_round.py [round_label]   (default: UTC time of the round)
"""
import os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qcommon import *

HERE = os.path.dirname(os.path.abspath(__file__))
SUBMITTED = os.path.join(DATA, "probes_submitted.csv")
HEADER = ["round", "name", "jobid", "mode", "qos", "node_type", "size", "req_min", "timemin_min",
          "submit_utc", "hours_to_maint", "testonly_start_utc", "message"]

def grid():
    g = []
    for nt in ("cpu", "gpu"):
        g.append(("debug", nt, "node", 10, None))
        g.append(("debug_preempt", nt, "node", 10, None))
        for size in ("node", "shared"):
            q = "regular" if size == "node" else "shared"
            for t in (10, 60, 360, 720):
                g.append((q, nt, size, t, None))
            for t in (360, 720):
                g.append((q, nt, size, t, 120))
        for t in (360, 720):          # preempt needs >= 2 h requested
            g.append(("preempt", nt, "node", t, None))
            g.append(("preempt", nt, "node", t, 120))
    # estimate-only long requests
    for nt in ("cpu", "gpu"):
        for size, q in (("node", "regular"), ("shared", "shared")):
            for t in (1440, 2880):
                g.append((q, nt, size, t, None))
    return g

def fmt(m):
    return "%d:%02d:00" % (m // 60, m % 60)

def sbatch_args(q, nt, size, t, tm, name):
    a = ["sbatch", "--parsable", "-A", ACCT[nt], "-q", q, "-C", nt, "-t", fmt(t), "-J", name,
         "-o", os.path.join(LOGS, "%x-%j.out")]
    if tm:
        a += ["--time-min", fmt(tm)]
    if size == "node":
        a += ["-N", "1"]
    elif nt == "cpu":
        a += ["-n", "1", "-c", "32", "--mem", "30G"]      # class S: 16 physical cores, < 30 GB
    else:
        a += ["-n", "1", "-c", "32", "--gpus", "1"]       # smallest GPU shared slot (1 GPU, 16 cores, 64 GB)
    return a + [os.path.join(HERE, "probe_job.sh")]

TEST_RE = re.compile(r"to start at (\S+)")

def to_utc(local):
    return local[:19] + "Z"          # TZ=UTC is set in qcommon

def main():
    os.makedirs(LOGS, exist_ok=True)
    t0 = now()
    if t0 >= END:
        print("measurement window over; no round"); return
    rnd = sys.argv[1] if len(sys.argv) > 1 else t0.strftime("r%m%d-%H%M")
    pending = sum(1 for j in my_jobs("PD") if j["name"].startswith(PREFIX + "probe"))
    rows = []
    for (q, nt, size, t, tm) in grid():
        name = "%sprobe-%s-%s-%s-%s-%dm%s" % (PREFIX, rnd, nt, q, size, t, ("-tm%d" % tm) if tm else "")
        tnow = now()
        need_min = tm if tm else t
        fits = (tnow + datetime.timedelta(minutes=need_min + 5)) < MAINT
        estimate_only = t >= 1440 or not fits
        args = sbatch_args(q, nt, size, t, tm, name)
        if estimate_only:
            rc, out = run(args[:1] + ["--test-only"] + args[1:])
            m = TEST_RE.search(out)
            mode = "test_only" if rc == 0 else "rejected"
            rows.append([rnd, name, "", mode, q, nt, size, t, tm or "", iso(tnow), hours_to_maint(tnow),
                         to_utc(m.group(1)) if m else "", out.replace("\n", " ")[:300]])
        elif pending >= MAX_PENDING:
            rows.append([rnd, name, "", "skipped_cap", q, nt, size, t, tm or "", iso(tnow), hours_to_maint(tnow), "", ""])
        else:
            rc, out = run(args)
            if rc == 0 and out.split(";")[0].isdigit():
                rows.append([rnd, name, out.split(";")[0], "submitted", q, nt, size, t, tm or "", iso(tnow),
                             hours_to_maint(tnow), "", ""])
                pending += 1
            else:
                rows.append([rnd, name, "", "rejected", q, nt, size, t, tm or "", iso(tnow), hours_to_maint(tnow),
                             "", out.replace("\n", " ")[:300]])
        time.sleep(2)
    append_csv(SUBMITTED, HEADER, rows)
    for r in rows:
        print(r[3], r[2], r[1], r[12][:120])

if __name__ == "__main__":
    main()
