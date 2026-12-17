#!/usr/bin/env python3
"""File-based fake of sbatch, squeue, sacct, and scancel for testing nat.py. Clock: NAT_NOW. DB: MOCK_DB."""
import json, os, subprocess, sys, time
DB = os.environ["MOCK_DB"]
NOW = int(os.environ.get("NAT_NOW") or time.time())
os.makedirs(os.path.join(DB, "jobs"), exist_ok=True)
tool, args = os.path.basename(sys.argv[0]), sys.argv[1:]
def load():
    out = {}
    for f in os.listdir(os.path.join(DB, "jobs")):
        out[f] = json.load(open(os.path.join(DB, "jobs", f)))
    return out
def state(j):
    if j.get("cancelled"): return "CANCELLED"
    if NOW < j["start"]: return "PENDING"
    if NOW < j["start"] + j["duration"]: return "RUNNING"
    return "COMPLETED"
if tool == "sbatch":
    if os.path.exists(os.path.join(DB, "sbatch_fail")):
        sys.stderr.write("sbatch: error: Batch job submission failed: mock failure\n"); sys.exit(1)
    with open(os.path.join(DB, "sbatch.log"), "a") as f: f.write(" ".join(args) + "\n")
    name, wrap, begin, i = "job", None, 0, 0
    while i < len(args):
        a = args[i]
        if a == "-J": name = args[i + 1]; i += 1
        elif a == "--wrap": wrap = args[i + 1]; i += 1
        elif a.startswith("--begin=now+"): begin = int(a.split("+")[1].replace("hours", "")) * 3600
        i += 1
    n = len(os.listdir(os.path.join(DB, "jobs"))) + 1000
    j = {"name": name, "submit": NOW, "start": NOW + begin + int(os.environ.get("MOCK_QUEUE_WAIT", "600")),
         "duration": int(os.environ.get("MOCK_JOB_SECONDS", "1800"))}
    if (name.startswith("nat-agent-") or name.startswith("nat-rehearse-")) and wrap:
        subprocess.call(["bash", "-c", wrap])     # agent cycles run at once and are finished afterwards
        j.update(start=NOW, duration=0)
    json.dump(j, open(os.path.join(DB, "jobs", str(n)), "w"))
    print(n)
elif tool == "squeue":
    for k, j in sorted(load().items()):
        if state(j) in ("PENDING", "RUNNING"): print("%s|%s|%s" % (k, j["name"], state(j)))
elif tool == "sacct":
    ids = args[args.index("-j") + 1].split(",")
    jobs = load()
    for k in ids:
        if k in jobs: print("%s|%s|%d" % (k, state(jobs[k]), 0 if jobs[k].get("cancelled") else jobs[k]["duration"]))
elif tool == "scancel":
    p = os.path.join(DB, "jobs", args[0])
    if os.path.exists(p):
        j = json.load(open(p)); j["cancelled"] = True; json.dump(j, open(p, "w"))
