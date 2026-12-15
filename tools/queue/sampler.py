#!/usr/bin/env python3
"""Background sample (every 30 min from scrontab): queue state per QOS and node type,
node states per partition, scheduler start estimates for our pending jobs, then collect.py.
Scheduler calls are spaced 60 s apart (rule: no polling more often than once a minute).
"""
import os, sys, collections, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qcommon import *
import collect

PARTS = {"regular_milan_ss11": "cpu", "shared_milan_ss11": "cpu", "gpu_ss11": "gpu", "shared_gpu_ss11": "gpu",
         "shared_urgent_milan_ss11": "cpu", "urgent_milan_ss11": "cpu", "urgent_gpu_ss11": "gpu", "cron": "login"}

def ntype(part):
    return "gpu" if "gpu" in part else ("cpu" if ("milan" in part) else part)

def main():
    t = now()
    if t > END + datetime.timedelta(minutes=45):
        collect.main()   # final collection; cancels every probe still pending
        if t > END + datetime.timedelta(minutes=75):
            # fallback if the session is gone: remove our own scrontab block (last action; it ends this job)
            print("window over; removing prep-q scrontab block")
            sys.stdout.flush()
            subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)), "scrontab_install.sh"), "remove"],
                           env=clean_env())
        return
    ts, h = iso(t), hours_to_maint(t)
    rows = []
    rc, out = run(["squeue", "-h", "-a", "-t", "PD,R", "-o", "%q|%T|%D|%P|%r"], timeout=300)
    agg = collections.defaultdict(lambda: [0, 0])
    for line in out.splitlines():
        p = line.split("|")
        if len(p) != 5: continue
        q, st, n, part, reason = p
        nt = ntype(part.split(",")[0])
        k = (q, nt, st)
        agg[k][0] += 1; agg[k][1] += int(n) if n.isdigit() else 0
        if st == "PENDING" and "ReqNodeNotAvail" in reason:
            k2 = (q, nt, "PENDING_maint_blocked"); agg[k2][0] += 1; agg[k2][1] += int(n) if n.isdigit() else 0
    for (q, nt, st), (j, n) in sorted(agg.items()):
        rows.append([ts, h, "jobs", q, nt, st, j, n])
    time.sleep(60)
    rc, out = run(["sinfo", "-h", "-o", "%R|%F"])
    for line in out.splitlines():
        p = line.split("|")
        if len(p) == 2 and p[0] in PARTS:
            a, i, o, tot = p[1].split("/")
            for st, v in (("alloc", a), ("idle", i), ("other", o), ("total", tot)):
                rows.append([ts, h, "nodes", p[0], PARTS[p[0]], st, "", v])
    append_csv(os.path.join(DATA, "sampling.csv"),
               ["utc", "hours_to_maint", "kind", "qos_or_partition", "node_type", "state", "jobs", "nodes"], rows)
    time.sleep(60)
    rc, out = run(["squeue", "--me", "--start", "-h", "-t", "PD", "-o", "%i|%j|%S|%r|%q|%l"])
    est = []
    for line in out.splitlines():
        p = line.split("|")
        if len(p) == 6 and p[1].startswith(PREFIX):
            est.append([ts, h, p[0], p[1], p[4], p[5], (p[2][:19] + "Z") if p[2][:2] == "20" else p[2], p[3]])
    append_csv(os.path.join(DATA, "start_estimates.csv"),
               ["utc", "hours_to_maint", "jobid", "name", "qos", "time_limit", "est_start_utc", "reason"], est)
    time.sleep(60)
    collect.main()
    print("sample", ts, len(rows), "rows,", len(est), "estimates")

if __name__ == "__main__":
    main()
