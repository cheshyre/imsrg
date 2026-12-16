"""Shared settings and helpers for the queue measurement (prep-q-)."""
import os, subprocess, datetime, csv, time

os.environ["TZ"] = "UTC"     # all Slurm commands below print UTC times

REPO = "/pscratch/sd/h/heinzm/nat-prep-queue"
DATA = os.path.join(REPO, "experiment/prep/queue/data")
SCRATCH = "/pscratch/sd/h/heinzm/nat-prep/queue"
LOGS = os.path.join(SCRATCH, "logs")
UTC = datetime.timezone.utc
MAINT = datetime.datetime(2026, 12, 16, 14, 0, tzinfo=UTC)      # maintenance start (06:00 PST)
END = datetime.datetime(2026, 12, 16, 12, 0, tzinfo=UTC)        # end of measurement window
WINDOW_START = "2026-12-15T12:00:00"                             # sacct -S (UTC)
PREFIX = "prep-q-"
MAX_PENDING = 40
ACCT = {"cpu": "m5410", "gpu": "m5410_g"}

def now():
    return datetime.datetime.now(UTC)

def iso(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")

def hours_to_maint(t=None):
    return round(((MAINT - (t or now())).total_seconds()) / 3600.0, 3)

def clean_env():
    """scrontab workaround from the NERSC docs: drop all inherited SLURM_* (and SBATCH_*) variables."""
    return {k: v for k, v in os.environ.items() if not (k.startswith("SLURM_") or k.startswith("SBATCH_"))}

def run(cmd, timeout=120):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       universal_newlines=True, env=clean_env(), timeout=timeout)
    return p.returncode, p.stdout.strip()

def append_csv(path, header, rows):
    new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(header)
        for r in rows:
            w.writerow(r)

def read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def my_jobs(states="PD,R"):
    """Our own jobs (prefix prep-q-) from one squeue call: list of dicts."""
    rc, out = run(["squeue", "--me", "-h", "-t", states, "-o", "%i|%j|%T|%q|%V|%S|%r"])
    res = []
    for line in out.splitlines():
        p = line.split("|")
        if len(p) == 7 and p[1].startswith(PREFIX):
            res.append(dict(zip(["jobid", "name", "state", "qos", "submit", "start", "reason"], p)))
    return res
