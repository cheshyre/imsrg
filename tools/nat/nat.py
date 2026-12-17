#!/usr/bin/env python3
"""nat.py: driver of the unsupervised natural-orbital study.

No model is called here except inside `cycle`, which runs one headless Claude Code call.
Everything the driver knows is in files under <workdir>/state, so any tick can be lost.
Python 3.6 compatible, standard library only.

Commands (see experiment/framework/RUNBOOK.md):
  init | pulse | loop | cycle | status | submit | bundle | jobs | runs | cancel | build | worktree
"""
import argparse, calendar, fcntl, json, os, re, shlex, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
FINAL = ("COMPLETED", "FAILED", "CANCELLED", "TIMEOUT", "OUT_OF_MEMORY", "NODE_FAIL", "PREEMPTED",
         "BOOT_FAIL", "DEADLINE", "GONE")
LIMIT_RE = re.compile(r"usage limit|limit reached|rate limit|rate_limit|out of (extra )?usage|quota|"
                      r"resets? (at|in) |overloaded|429", re.I)


# ----------------------------------------------------------------------------- basics
def now():
    return int(os.environ.get("NAT_NOW") or time.time())


def iso(t):
    return time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(t)) if t else "-"


def parse_iso(s):
    return calendar.timegm(time.strptime(s.strip()[:16], "%Y-%m-%dT%H:%M"))


def sh(cmd, cwd=None, timeout=None, env=None):
    """Run a command; return (rc, stdout+stderr). Never raises."""
    try:
        p = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           universal_newlines=True, timeout=timeout, env=env)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        return 124, "timeout"
    except OSError as e:
        return 127, str(e)


def slurm_env():
    """Environment without inherited SLURM_* variables (needed for sbatch inside a scrontab job)."""
    return dict((k, v) for k, v in os.environ.items() if not k.startswith("SLURM_"))


def load_cfg():
    path = os.environ.get("NAT_CONFIG") or os.path.join(REPO, "experiment", "framework", "config.json")
    cfg = json.load(open(path))
    for key, var in (("workdir", "NAT_WORKDIR"), ("launcher", "NAT_LAUNCHER"), ("repo_url", "NAT_REPO_URL")):
        if os.environ.get(var):
            cfg[key] = os.environ[var]
    return cfg


class Ctx(object):
    def __init__(self):
        self.cfg = load_cfg()
        self.W = self.cfg["workdir"]
        self.S = os.path.join(self.W, "state")
        self.main = os.path.join(self.W, "main")
        self.threads = self.cfg["threads"]
        # The director may widen or narrow a few settings without touching main.
        over = read_json(os.path.join(self.W, "threads", "director", "lead", "experiment", "director",
                                      "CONFIG_OVERRIDES.json"), {})
        if isinstance(over, dict):
            qos = [q for q in over.get("qos_allowed", []) if q in ("regular", "shared", "overrun", "preempt")] \
                if isinstance(over.get("qos_allowed"), list) else []
            if qos:
                self.cfg["qos_allowed"] = qos
            b = over.get("budget") if isinstance(over.get("budget"), dict) else {}
            for k in ("cpu_node_hours", "gpu_node_hours"):
                if isinstance(b.get(k), (int, float)) and b[k] >= 0:
                    self.cfg["budget"][k] = b[k]
            if isinstance(b.get("allow_cpu_overrun"), bool):
                self.cfg["budget"]["allow_cpu_overrun"] = b["allow_cpu_overrun"]

    def wt(self, T):
        return os.path.join(self.W, "threads", T, "lead")

    def branch(self, T):
        return self.cfg["branch_prefix"] + T

    def rdir(self, T):
        return self.threads[T].get("dir", "experiment/threads/" + T)

    def log(self, msg):
        os.makedirs(os.path.join(self.S, "logs"), exist_ok=True)
        with open(os.path.join(self.S, "logs", "pulse.log"), "a") as f:
            f.write("%s %s\n" % (iso(now()), msg))


class Locked(object):
    """JSON file with an exclusive lock for read-modify-write."""

    def __init__(self, path, default):
        self.path, self.default = path, default

    def __enter__(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        self.lock = open(self.path + ".lock", "w")
        fcntl.flock(self.lock, fcntl.LOCK_EX)
        try:
            self.data = json.load(open(self.path))
        except (IOError, ValueError):
            self.data = self.default
        return self.data

    def __exit__(self, *exc):
        if exc[0] is None:
            tmp = self.path + ".tmp"
            json.dump(self.data, open(tmp, "w"), indent=1, sort_keys=True)
            os.rename(tmp, self.path)
        fcntl.flock(self.lock, fcntl.LOCK_UN)
        self.lock.close()


def read_json(path, default):
    try:
        return json.load(open(path))
    except (IOError, ValueError):
        return default


def first_line(path, skip_headings=True):
    try:
        for line in open(path):
            s = line.strip()
            if s and not (skip_headings and s.startswith("#")):
                return s
    except IOError:
        pass
    return ""


# ----------------------------------------------------------------------------- init
def cmd_init(c, a):
    cfg = c.cfg
    for d in ("state/logs", "state/cycles", "state/inbox", "threads", "builds", "products", "runs"):
        os.makedirs(os.path.join(c.W, d), exist_ok=True)
    if not os.path.isdir(os.path.join(c.main, ".git")):
        rc, out = sh(["git", "clone", "-b", cfg["main_branch"], cfg["repo_url"], c.main], timeout=1800)
        if rc:
            sys.exit("clone failed: " + out)
    g = ["git", "-C", c.main]
    for k in ("name", "email"):
        if sh(g + ["config", "user." + k])[0]:
            sh(g + ["config", "user." + k, cfg["git_user"][k]])
    hook = os.path.join(c.main, ".git", "hooks", "pre-push")
    sh(["cp", os.path.join(c.main, "tools", "nat", "hooks", "pre-push"), hook])
    os.chmod(hook, 0o755)
    for T in c.threads:
        if os.path.isdir(c.wt(T)):
            continue
        br = c.branch(T)
        have_local = sh(g + ["rev-parse", "--verify", "-q", "refs/heads/" + br])[0] == 0
        have_remote = sh(g + ["rev-parse", "--verify", "-q", "refs/remotes/origin/" + br])[0] == 0
        if have_local:
            cmdl = g + ["worktree", "add", c.wt(T), br]
        elif have_remote:
            cmdl = g + ["worktree", "add", "-b", br, c.wt(T), "origin/" + br]
        else:
            cmdl = g + ["worktree", "add", "-b", br, c.wt(T), cfg["main_branch"]]
        rc, out = sh(cmdl)
        if rc:
            sys.exit("worktree for %s failed: %s" % (T, out))
    steer = os.path.join(c.W, "STEERING.md")
    if not os.path.exists(steer):
        open(steer, "w").write("")
    rc, claude = sh(["bash", "-lc", "command -v claude"])
    env = read_json(os.path.join(c.S, "env.json"), {})
    if os.environ.get("NAT_CLAUDE_BIN"):
        env["claude_bin"] = os.environ["NAT_CLAUDE_BIN"]
    elif "claude_bin" not in env:
        cand = claude.strip().splitlines()[-1] if rc == 0 and claude.strip() else ""
        if not os.path.isfile(cand):          # an alias or a function: look on PATH instead
            import shutil
            cand = shutil.which("claude") or "claude"
        env["claude_bin"] = cand
    json.dump(env, open(os.path.join(c.S, "env.json"), "w"), indent=1)
    with Locked(os.path.join(c.S, "state.json"), {}) as st:
        st.setdefault("start", now())
        st.setdefault("threads", {})
    print("initialized %s (claude: %s)" % (c.W, env["claude_bin"]))


# ----------------------------------------------------------------------------- jobs
def jobs_path(c):
    return os.path.join(c.S, "jobs.json")


def refresh_jobs(c):
    """Update job states from squeue/sacct; return {thread: [finished job ids not yet reported]}."""
    user = os.environ.get("USER", "")
    rc, out = sh(["squeue", "-u", user, "-h", "-o", "%i|%j|%T"], timeout=120)
    if rc:
        c.log("squeue failed: " + out.strip()[:200])
        return {}, {}
    live = {}
    for line in out.splitlines():
        p = line.strip().split("|")
        if len(p) == 3:
            live[p[0]] = (p[1], p[2])
    news = {}
    with Locked(jobs_path(c), {}) as jobs:
        missing = [j for j, d in jobs.items() if d["state"] not in FINAL and j not in live]
        final = {}
        if missing:
            rc, out = sh(["sacct", "-X", "-n", "-P", "-j", ",".join(missing), "-o", "JobID,State,ElapsedRaw"],
                         timeout=120)
            for line in out.splitlines() if rc == 0 else []:
                p = line.strip().split("|")
                if len(p) >= 3:
                    final[p[0]] = (p[1].split()[0], p[2])
        for j, d in jobs.items():
            if d["state"] in FINAL:
                continue
            if j in live:
                d["state"] = live[j][1]
            elif j in final and final[j][0] not in ("PENDING", "RUNNING"):
                d["state"] = final[j][0] if final[j][0] in FINAL else "GONE"
                try:
                    d["elapsed_s"] = int(final[j][1])
                except ValueError:
                    pass
            else:
                d["misses"] = d.get("misses", 0) + 1
                if d["misses"] >= 3:
                    d["state"] = "GONE"
            if d["state"] in FINAL and not d.get("reported"):
                d["reported"] = True
                news.setdefault(d["thread"], []).append("%s %s %s %s" % (j, d["name"], d["state"], d.get("run_dir", "")))
    for T, lines in news.items():
        with open(os.path.join(c.S, "inbox", T + ".txt"), "a") as f:
            f.write("\n".join(lines) + "\n")
    return news, live


def used_hours(jobs, kind, thread=None):
    """Node-hours charged or reserved: actual for finished jobs, requested for pending and running ones."""
    tot = 0.0
    for d in jobs.values():
        if d.get("kind") != kind or (thread and d.get("thread") != thread):
            continue
        if d["state"] in FINAL:
            if "elapsed_s" in d and d.get("req_s"):
                tot += d["node_hours"] * min(1.0, float(d["elapsed_s"]) / d["req_s"])
            elif d["state"] not in ("CANCELLED", "GONE"):
                tot += d["node_hours"]
        else:
            tot += d["node_hours"]
    return tot


def thread_caps(c, T):
    caps = {"cpu": c.threads[T].get("cpu_node_hours", 0), "gpu": c.threads[T].get("gpu_node_hours", 0)}
    over = read_json(os.path.join(c.wt("director"), "experiment", "director", "BUDGET.json"), {}) \
        if "director" in c.threads else {}
    if isinstance(over.get(T), dict):
        for k in ("cpu", "gpu"):
            if isinstance(over[T].get(k), (int, float)) and over[T][k] >= 0:
                caps[k] = over[T][k]
    return caps


def cmd_submit(c, a):
    cfg = c.cfg
    T = a.thread
    if T not in c.threads:
        sys.exit("REFUSED: unknown thread " + T)
    if not re.match(r"^[A-Za-z0-9_.-]{1,60}$", a.name):
        sys.exit("REFUSED: job name must match [A-Za-z0-9_.-]{1,60}")
    m = re.match(r"^(\d{1,2}):(\d{2}):(\d{2})$", a.time)
    if not m:
        sys.exit("REFUSED: time limit must be HH:MM:SS")
    req_s = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
    if req_s > 48 * 3600 or req_s < 60:
        sys.exit("REFUSED: time limit must be between 00:01:00 and 48:00:00")
    if a.qos not in cfg["qos_allowed"]:
        sys.exit("REFUSED: QOS %s is not allowed (allowed: %s)" % (a.qos, ", ".join(cfg["qos_allowed"])))
    if not os.path.isfile(a.script):
        sys.exit("REFUSED: script not found: " + a.script)
    st = read_json(os.path.join(c.S, "state.json"), {})
    start = st.get("start", now())
    if now() > start + cfg["freeze_after_h"] * 3600 and not a.name.startswith("build"):
        sys.exit("REFUSED: the run is frozen; no new compute jobs start")
    if a.qos == "shared":
        frac = (a.gpus / 4.0) if a.node == "gpu" else (a.cpus / 256.0)
        if frac <= 0 or frac > 0.5:
            sys.exit("REFUSED: shared jobs need --cpus (2 to 128 logical CPUs) or --gpus (1 or 2)")
        nh = frac * req_s / 3600.0
    else:
        nh = a.nodes * req_s / 3600.0
    with Locked(jobs_path(c), {}) as jobs:
        pending = sum(1 for d in jobs.values() if d["state"] == "PENDING")
        if pending >= cfg["max_pending_jobs"]:
            sys.exit("REFUSED: %d jobs are already pending (limit %d)" % (pending, cfg["max_pending_jobs"]))
        cap = thread_caps(c, T)[a.node]
        used = used_hours(jobs, a.node, T)
        if used + nh > cap:
            sys.exit("REFUSED: thread %s would use %.1f of its %.0f %s node-hours. Ask the director for more "
                     "(write the request into your STATUS.md)." % (T, used + nh, cap, a.node))
        gcap = cfg["budget"][a.node + "_node_hours"]
        gused = used_hours(jobs, a.node)
        if gused + nh > gcap and not (a.node == "cpu" and cfg["budget"].get("allow_cpu_overrun")):
            sys.exit("REFUSED: global %s budget reached (%.0f of %.0f node-hours)" % (a.node, gused, gcap))
        run_dir = os.path.abspath(a.run_dir or os.path.dirname(a.script))
        name = "nat-%s-%s" % (T, a.name)
        cmd = ["sbatch", "--parsable", "-A", cfg["accounts"][a.node], "-C", a.node, "-q", a.qos, "-t", a.time,
               "-J", name, "-o", os.path.join(run_dir, "slurm-%j.out")]
        if a.qos == "shared":
            cmd += ["-n", "1"]
            cmd += ["-c", str(a.cpus if a.node == "cpu" else 32 * a.gpus)]
            if a.node == "gpu":
                cmd += ["--gpus", str(a.gpus)]
            if a.mem:
                cmd += ["--mem", a.mem]
        else:
            cmd += ["-N", str(a.nodes)]
            if a.node == "gpu":
                cmd += ["--gpus-per-node", "4"]
        if a.after:
            cmd += ["--dependency=afterok:" + a.after.replace(",", ":"), "--kill-on-invalid-dep=yes"]
        cmd.append(os.path.abspath(a.script))
        rc, out = sh(cmd, env=slurm_env(), timeout=120)
        jid = out.strip().split(";")[0].splitlines()[-1] if out.strip() else ""
        if rc or not jid.isdigit():
            sys.exit("REFUSED by sbatch: " + out.strip()[:400])
        jobs[jid] = {"name": name, "thread": T, "kind": a.node, "qos": a.qos, "state": "PENDING",
                     "submit": now(), "node_hours": round(nh, 3), "req_s": req_s, "run_dir": run_dir}
    print(jid)


def cmd_cancel(c, a):
    with Locked(jobs_path(c), {}) as jobs:
        d = jobs.get(a.jobid)
        if not d or d["thread"] != a.thread:
            sys.exit("REFUSED: job %s does not belong to thread %s" % (a.jobid, a.thread))
        rc, out = sh(["scancel", a.jobid], timeout=60)
        print("scancel %s rc=%d %s" % (a.jobid, rc, out.strip()))


def cmd_jobs(c, a):
    jobs = read_json(jobs_path(c), {})
    print("jobid name state node_hours submitted run_dir")
    for j in sorted(jobs, key=lambda x: jobs[x]["submit"]):
        d = jobs[j]
        if a.thread and d["thread"] != a.thread:
            continue
        print(j, d["name"], d["state"], d["node_hours"], iso(d["submit"]), d.get("run_dir", ""))
    for kind in ("cpu", "gpu"):
        if a.thread:
            print("# %s node-hours of thread %s: %.1f of %.0f" % (kind, a.thread, used_hours(jobs, kind, a.thread),
                                                                 thread_caps(c, a.thread)[kind]))
        print("# %s node-hours, all threads: %.1f of %.0f" % (kind, used_hours(jobs, kind),
                                                             c.cfg["budget"][kind + "_node_hours"]))


# ----------------------------------------------------------------------------- bundles of runs
def cpu_list(slot, threads, phys):
    c0 = slot * threads
    return "%d-%d,%d-%d" % (c0, c0 + threads - 1, c0 + phys, c0 + phys + threads - 1)


def cmd_bundle(c, a):
    lay = read_json(os.path.join(REPO, "experiment", "framework", "layouts.json"), {}).get(a.layout)
    if not lay:
        sys.exit("REFUSED: unknown layout %s (see experiment/framework/layouts.json)" % a.layout)
    binary = a.build if os.path.sep in a.build else c.cfg["builds"].get(a.build, "")
    if not os.path.isfile(binary):
        sys.exit("REFUSED: binary not found for build '%s': %s" % (a.build, binary))
    runs = []
    for line in open(a.runs):
        line = line.strip()
        if line and not line.startswith("#"):
            rid, _, args = line.partition(" ")
            if not re.match(r"^[A-Za-z0-9_.+-]+$", rid) or not args.strip():
                sys.exit("REFUSED: bad run line (need '<run_id> <imsrg++ arguments>'): " + line[:80])
            runs.append((rid, args.strip()))
    base = os.path.join(c.W, "runs", a.thread, a.name)
    os.makedirs(base, exist_ok=True)
    todo = []
    for rid, args in runs:
        d = os.path.join(base, rid)
        if os.path.exists(os.path.join(d, "rc")) and open(os.path.join(d, "rc")).read().strip() == "0" \
                and not a.force:
            continue  # finished runs are never repeated
        todo.append((rid, args, d))
    if not todo:
        print("nothing to do: all %d runs are finished" % len(runs))
        return
    shared_gpu = lay.get("mode") == "gpu-shared"   # one GPU slot: 1 A100, 16 cores (32 logical), 64 GB
    n, t = (lay["runs_per_job"] if shared_gpu else lay["runs_per_node"]), lay["threads"]
    phys = 16 if shared_gpu else (128 if lay["node"] == "cpu" else 64)
    if n * t > phys:
        sys.exit("REFUSED: layout uses more than %d cores" % phys)
    if lay["node"] == "gpu" and not shared_gpu:
        sys.exit("REFUSED: GPU layouts must be of mode gpu-shared (runs need an srun step with --gpus)")
    m = re.match(r"^(\d{1,2}):(\d{2}):(\d{2})$", a.time)
    if not m:
        sys.exit("REFUSED: time limit must be HH:MM:SS")
    run_s = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) - 120
    ids = []
    for k in range(0, len(todo), n):
        chunk = todo[k:k + n]
        script = os.path.join(base, "job_%03d.sh" % (k // n))
        if shared_gpu:
            # The runs must start inside one srun step that holds the GPU; a bare batch step cannot use it.
            outer, script = script, os.path.join(base, "job_%03d.inner.sh" % (k // n))
            open(outer, "w").write("#!/bin/bash\n# generated by nat.py bundle; layout %s\n%s\nsrun -n1 -c32 --gpus=1 bash %s\n"
                                   % (a.layout, lay.get("preamble", ""), shlex.quote(script)))
            os.chmod(outer, 0o755)
        with open(script, "w") as f:
            f.write("#!/bin/bash\n# generated by nat.py bundle; layout %s; %d runs side by side\n" % (a.layout, len(chunk)))
            f.write(("" if shared_gpu else lay.get("preamble", "")) + "\n")
            for slot, (rid, args, d) in enumerate(chunk):
                os.makedirs(d, exist_ok=True)
                if "scratch=AUTO" in args:
                    os.makedirs(os.path.join(d, "scr"), exist_ok=True)
                    args = args.replace("scratch=AUTO", "scratch=" + os.path.join(d, "scr"))
                if "intfile=" not in args:
                    args += " intfile=%s flowfile=%s.flow" % (rid, rid)
                open(os.path.join(d, "args.txt"), "w").write(args + "\n")
                envs = "OMP_NUM_THREADS=%d OPENBLAS_NUM_THREADS=1" % t
                pin = "taskset -c %s " % cpu_list(slot, t, phys)
                if shared_gpu:      # inside the slot's cpuset: no pinning, as measured in experiment/prep/e8
                    envs += " OMP_PROC_BIND=false"
                    pin = ""
                f.write("( cd %s && echo \"start $(date -u +%%FT%%TZ) $(hostname) job ${SLURM_JOB_ID:-none}\" > run.info && "
                        "%s timeout %d /usr/bin/time -v -o time.txt %s%s %s > out.txt 2>&1; "
                        "echo $? > rc; echo \"end $(date -u +%%FT%%TZ)\" >> run.info ) &\n"
                        % (shlex.quote(d), envs, run_s, pin, shlex.quote(binary), args))
            f.write("wait\n")
        os.chmod(script, 0o755)
        sub = argparse.Namespace(thread=a.thread, name="%s-%03d" % (a.name, k // n), node=lay["node"],
                                 qos="shared" if shared_gpu else "regular", time=a.time, nodes=1, cpus=0,
                                 gpus=1 if shared_gpu else 0, mem=None, after=a.after, run_dir=base,
                                 script=outer if shared_gpu else script)
        import io
        buf, old = io.StringIO(), sys.stdout
        sys.stdout = buf
        try:
            cmd_submit(c, sub)
        finally:
            sys.stdout = old
        ids.append(buf.getvalue().strip())
    print("submitted %d runs in %d jobs: %s" % (len(todo), len(ids), " ".join(ids)))
    print("run directories: " + base)


def cmd_runs(c, a):
    base = os.path.join(c.W, "runs", a.thread, a.name) if a.name else os.path.join(c.W, "runs", a.thread)
    print("run state rc wall_s maxrss_gb dir")
    for root, dirs, files in sorted(os.walk(base)):
        if "args.txt" not in files:
            continue
        rc = open(os.path.join(root, "rc")).read().strip() if "rc" in files else ""
        wall = rss = ""
        if "time.txt" in files:
            txt = open(os.path.join(root, "time.txt")).read()
            m = re.search(r"Elapsed \(wall clock\) time.*: ([\d:.]+)", txt)
            if m:
                parts = [float(x) for x in m.group(1).split(":")]
                wall = "%d" % sum(x * 60 ** i for i, x in enumerate(reversed(parts)))
            m = re.search(r"Maximum resident set size \(kbytes\): (\d+)", txt)
            if m:
                rss = "%.1f" % (int(m.group(1)) / 1048576.0)
        state = "done" if rc == "0" else ("failed" if rc else ("running" if "run.info" in files else "pending"))
        print(os.path.basename(root), state, rc or "-", wall or "-", rss or "-", root)


# ----------------------------------------------------------------------------- builds and worktrees
def cmd_build(c, a):
    src = os.path.abspath(a.worktree)
    rc, dirty = sh(["git", "-C", src, "status", "--porcelain", "--", "src", "tools"])
    if rc or dirty.strip():
        sys.exit("REFUSED: commit your changes in src/ and tools/ first; a build is named by its commit")
    sha = sh(["git", "-C", src, "rev-parse", "--short=7", "HEAD"])[1].strip()
    tag = sha + ("-gpu" if a.gpu else "")
    bdir = os.path.join(c.W, "builds", tag)
    exe = os.path.join(bdir, "imsrg++") if a.gpu else os.path.join(bdir, "libsci-zen3", "imsrg++")
    if os.path.isfile(exe) and os.path.isfile(os.path.join(bdir, "CHECK")):
        print(exe)
        return
    os.makedirs(bdir, exist_ok=True)
    script = os.path.join(bdir, "build.sh")
    if a.gpu:
        build = "%s/tools/build-perlmutter-gpu.sh %s %s" % (src, bdir, c.cfg["gpu_build_args"])
    else:
        build = "%s/tools/build-perlmutter.sh libsci-zen3 %s 16" % (src, bdir)
    open(script, "w").write("#!/bin/bash\nset -e\n%s > %s/build.log 2>&1\n"
                            "OMP_NUM_THREADS=8 %s/tools/check-build.sh %s %s/check > %s/CHECK 2>&1\n"
                            % (build, bdir, src, exe, bdir, bdir))
    os.chmod(script, 0o755)
    sub = argparse.Namespace(thread=a.thread, name="build-" + tag, node="gpu" if a.gpu else "cpu", qos="shared",
                             time="01:00:00", nodes=1, cpus=32, gpus=1 if a.gpu else 0, mem="60G" if not a.gpu else None,
                             after=None, run_dir=bdir, script=script)
    cmd_submit(c, sub)
    print("build job submitted; binary will be %s; it is usable when %s/CHECK shows the reference values" % (exe, bdir))


def cmd_worktree(c, a):
    T = a.thread
    path = os.path.join(c.W, "threads", T, "agents", a.task)
    g = ["git", "-C", c.wt(T)]
    if a.action == "add":
        base = os.path.join(c.W, "threads", T, "agents")
        if os.path.isdir(base) and len(os.listdir(base)) >= 3 and not os.path.isdir(path):
            sys.exit("REFUSED: thread %s already has 3 agent checkouts; remove one first" % T)
        if not os.path.isdir(path):
            rc, out = sh(g + ["worktree", "add", "-b", "%s.%s" % (c.branch(T), a.task), path, c.branch(T)])
            if rc:
                sys.exit("worktree add failed: " + out)
        print(path)
    else:
        rc, out = sh(g + ["worktree", "remove", path])
        print(out.strip() or "removed " + path)


# ----------------------------------------------------------------------------- one agent cycle
def cmd_cycle(c, a):
    T, cdir = a.thread, a.cycledir
    env = read_json(os.path.join(c.S, "env.json"), {})
    th = c.threads[T]
    prompt = open(os.path.join(cdir, "prompt.md")).read()
    base = [env.get("claude_bin", "claude"), "-p", prompt, "--model", th.get("model", "opus"),
            "--permission-mode", c.cfg["permission_mode"], "--output-format", "json",
            "--max-budget-usd", str(th.get("max_budget_usd", c.cfg["usage"]["cycle_usd"]))]
    extra = [x.replace("{MAIN}", c.main) for x in c.cfg.get("claude_extra_args", [])]
    t0 = time.time()
    fallback = False
    # If the driver was started from inside a Claude Code session, do not pass that session's markers on.
    cenv = dict((k, v) for k, v in os.environ.items() if k not in ("CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT", "CLAUDE_CODE_SSE_PORT"))
    for cmd in (base + extra, base):
        t1 = time.time()
        with open(os.path.join(cdir, "result.json"), "w") as out, open(os.path.join(cdir, "stderr.txt"), "w") as err:
            try:
                rc = subprocess.run(cmd, cwd=c.wt(T), stdout=out, stderr=err, stdin=subprocess.DEVNULL, env=cenv,
                                    timeout=c.cfg["cycle_timeout_s"]).returncode
            except subprocess.TimeoutExpired:
                rc = 124
            except OSError as e:
                err.write("cannot start claude: %s\n" % e)
                rc = 127
        text = open(os.path.join(cdir, "result.json")).read()[-5000:] + open(os.path.join(cdir, "stderr.txt")).read()[-5000:]
        # A start-up failure that is not a usage limit may come from the extra arguments
        # (settings file, system prompt file): try once more without them.
        if rc not in (0, 124) and time.time() - t1 < 20 and extra and not fallback and not LIMIT_RE.search(text):
            os.rename(os.path.join(cdir, "stderr.txt"), os.path.join(cdir, "stderr.first.txt"))
            fallback = True
            continue
        break
    # Safety net: keep the thread's record even if the agent did not commit.
    sh(["git", "-C", c.wt(T), "add", "-A", "--", c.rdir(T)])
    if sh(["git", "-C", c.wt(T), "diff", "--cached", "--quiet"])[0] != 0:
        sh(["git", "-C", c.wt(T), "commit", "-q", "-m", "%s: record after cycle %s (driver)" % (T, os.path.basename(cdir))])
    json.dump({"rc": rc, "seconds": int(time.time() - t0), "end": now(), "without_extra_args": fallback},
              open(os.path.join(cdir, "done.json"), "w"))


def classify(cdir):
    """Return (ok, limit, cost) of a finished cycle."""
    done = read_json(os.path.join(cdir, "done.json"), None)
    if done is None:
        return False, False, 0.0
    text = ""
    for fn in ("result.json", "stderr.txt"):
        try:
            text += open(os.path.join(cdir, fn)).read()[-20000:]
        except IOError:
            pass
    res = read_json(os.path.join(cdir, "result.json"), {})
    res = res if isinstance(res, dict) else {}
    ok = done["rc"] == 0 and not res.get("is_error", False)
    if str(res.get("subtype", "")).startswith("error_max"):
        ok = True  # stopped by its own budget or turn cap: a normal end, the files hold the state
    cost = res.get("total_cost_usd") or 0.0
    limit = (not ok) and bool(LIMIT_RE.search(text))
    if ok and res.get("num_turns", 99) <= 2 and LIMIT_RE.search(str(res.get("result", ""))):
        ok, limit = False, True  # the limit message came back as a normal one-turn result
    return ok, limit, float(cost)


def cycle_running(c, T, run, live):
    if run.get("jobid"):
        return run["jobid"] in live
    if run.get("pid"):
        try:
            os.kill(run["pid"], 0)
        except OSError:
            return False
        return not os.path.exists(os.path.join(run["dir"], "done.json"))
    return False


def launch(c, T, st, tst, header):
    n = tst.get("cycles", 0) + 1
    cdir = os.path.join(c.S, "cycles", T, "%04d" % n)
    os.makedirs(cdir, exist_ok=True)
    tmpl = "director_cycle.md" if T == "director" else "lead_cycle.md"
    body = open(os.path.join(c.main, "experiment", "framework", "prompts", tmpl)).read()
    body = body.replace("{THREAD}", T).replace("{DIR}", c.rdir(T)).replace("{WORKDIR}", c.W) \
               .replace("{NAT}", "python3 %s" % os.path.join(c.main, "tools", "nat", "nat.py"))
    open(os.path.join(cdir, "prompt.md"), "w").write(header + "\n" + body)
    cmd = [sys.executable, os.path.join(c.main, "tools", "nat", "nat.py"), "cycle", T, cdir]
    run = {"n": n, "dir": cdir, "start": now()}
    if c.cfg["launcher"] == "slurm-cron":
        path = "export PATH=%s:$PATH; " % shlex.quote(c.cfg["extra_path"]) if c.cfg.get("extra_path") else ""
        wrap = "unset ${!SLURM_@}; %s%s" % (path, " ".join(shlex.quote(x) for x in cmd))
        sb = ["sbatch", "--parsable", "-q", "cron", "-C", "cron", "-A", c.cfg["accounts"]["cpu"], "-c", "2",
              "-t", c.cfg["cycle_time_limit"], "-J", "nat-agent-" + T, "-o", os.path.join(cdir, "slurm.out")] \
            + c.cfg.get("cron_sbatch_extra", []) + ["--wrap", wrap]
        rc, out = sh(sb, env=slurm_env(), timeout=120)
        jid = out.strip().split(";")[0].splitlines()[-1] if out.strip() else ""
        if rc or not jid.isdigit():
            c.log("launch %s failed: %s" % (T, out.strip()[:200]))
            return False
        run["jobid"] = jid
    else:
        log = open(os.path.join(cdir, "launcher.log"), "w")
        p = subprocess.Popen(cmd, stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
        run["pid"] = p.pid
    tst["cycles"] = n
    tst["running"] = run
    c.log("launched %s cycle %d" % (T, n))
    return True


def next_hint(c, T):
    """The lead's request for its next cycle: asap | jobs | at <iso> | done."""
    s = first_line(os.path.join(c.wt(T), c.rdir(T), "NEXT"), skip_headings=False).lower()
    return s or "asap"


def cmd_pulse(c, a):
    lockf = open(os.path.join(c.S, "pulse.lock"), "w")
    try:
        fcntl.flock(lockf, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except IOError:
        return  # another pulse is running
    cfg, t = c.cfg, now()
    news, live = refresh_jobs(c)
    jobs = read_json(jobs_path(c), {})
    with Locked(os.path.join(c.S, "state.json"), {}) as st:
        st.setdefault("start", t)
        st.setdefault("threads", {})
        hours = (t - st["start"]) / 3600.0
        ended = hours >= cfg["end_after_h"]
        active_req = set()
        if "director" in c.threads:
            try:
                active_req = set(open(os.path.join(c.wt("director"), "experiment", "director", "ACTIVATE")).read().split())
            except IOError:
                pass
        day = time.strftime("%Y-%m-%d", time.gmtime(t))
        usd = st.setdefault("usd", {"day": day, "today": 0.0, "total": 0.0})
        if usd["day"] != day:
            usd.update(day=day, today=0.0)
        # 1. finished cycles
        limit_hit = False
        for T in c.threads:
            tst = st["threads"].setdefault(T, {"cycles": 0})
            run = tst.get("running")
            if run and st.get("canary") == T and t - run["start"] >= 600 and cycle_running(c, T, run, live):
                st.update(canary=None, pause_minutes=0)  # the probe has worked for 10 minutes: the limit is gone
            if run and not cycle_running(c, T, run, live):
                ok, limit, cost = classify(run["dir"])
                usd["today"] += cost
                usd["total"] += cost
                tst.update(running=None, last_end=t, last_ok=ok)
                was_canary = st.get("canary") == T
                if was_canary:
                    st["canary"] = None
                if ok:
                    tst["fails"] = 0
                    if was_canary:
                        st["pause_minutes"] = 0
                elif limit:
                    limit_hit = True
                else:
                    tst["fails"] = tst.get("fails", 0) + 1
                    back = min(cfg["usage"]["max_backoff_min"], 30 * 2 ** (tst["fails"] - 1))
                    tst["retry_after"] = t + back * 60
                c.log("cycle %s %d finished ok=%s limit=%s cost=%.2f" % (T, run["n"], ok, limit, cost))
        if limit_hit:
            # A usage limit stops every agent: pause all launches, then probe with one thread.
            # Each further hit doubles the pause, up to the length of a usage window.
            pm = min(cfg["usage"]["max_pause_min"], max(cfg["usage"]["pause_min"], 2 * st.get("pause_minutes", 0)))
            st.update(pause_until=t + pm * 60, pause_minutes=pm)
        # 2. activation of waiting threads
        for T, th in c.threads.items():
            tst = st["threads"][T]
            if "active" not in tst:
                tst["active"] = th.get("start", "active") == "active"
            if not tst["active"] and (T in active_req or hours >= th.get("auto_activate_h", 1e9)):
                tst["active"] = True
                c.log("activated %s" % T)
        # 3. launches
        manual = os.path.exists(os.path.join(c.S, "PAUSE"))  # `touch <workdir>/state/PAUSE` stops new agent cycles
        paused = t < st.get("pause_until", 0) or manual
        canary_mode = (not paused) and st.get("pause_minutes", 0) > 0
        steering = ""
        try:
            steering = open(os.path.join(c.W, "STEERING.md")).read().strip()
        except IOError:
            pass
        order = sorted(c.threads, key=lambda T: st["threads"][T].get("last_end", 0))
        for T in order:
            th, tst = c.threads[T], st["threads"][T]
            if ended or paused or not tst["active"] or tst.get("running"):
                continue
            if canary_mode and st.get("canary"):
                continue  # one probe at a time after a usage pause
            if t < tst.get("retry_after", 0) or usd["today"] >= cfg["usage"]["daily_usd"]:
                continue
            cd = tst.setdefault("per_day", {"day": day, "n": 0})
            if cd["day"] != day:
                cd.update(day=day, n=0)
            if cd["n"] >= th.get("max_cycles_per_day", 8):
                continue
            inbox_path = os.path.join(c.S, "inbox", T + ".txt")
            inbox = open(inbox_path).read().strip() if os.path.exists(inbox_path) else ""
            since = (t - tst["last_end"]) / 3600.0 if tst.get("last_end") else 1e9
            hint = next_hint(c, T) if tst.get("cycles") else "asap"
            if hours < th.get("first_after_h", 0):
                continue
            if th.get("period_h"):
                due = since >= th["period_h"]
            elif hint.startswith("done"):
                due = bool(inbox) or since >= 24  # a finished thread still reads the director's directives once a day
            elif hint.startswith("jobs"):
                due = bool(inbox) or since >= cfg["max_gap_h"]
            elif hint.startswith("at "):
                try:
                    due = t >= parse_iso(hint[3:]) or bool(inbox)
                except ValueError:
                    due = True
            else:
                due = since >= cfg["min_gap_h"]
            if not due and not (tst.get("last_ok") is False and since >= cfg["min_gap_h"]):
                continue
            caps = thread_caps(c, T)
            header = "\n".join([
                "THREAD: %s" % T, "CYCLE: %d" % (tst.get("cycles", 0) + 1), "NOW (UTC): %s" % iso(t),
                "CYCLE LENGTH: about %d minutes of work; start nothing new after three quarters of it" % th.get("cycle_minutes", 60),
                "RUN HOUR: %.0f of %d (freeze at hour %d: no new compute jobs after it)" % (hours, cfg["end_after_h"], cfg["freeze_after_h"]),
                "NODE-HOURS USED BY THIS THREAD: cpu %.0f of %.0f, gpu %.0f of %.0f" % (
                    used_hours(jobs, "cpu", T), caps["cpu"], used_hours(jobs, "gpu", T), caps["gpu"]),
                "LAST CYCLE: %s" % ("none" if not tst.get("last_end") else
                                    ("ended %s, %s" % (iso(tst["last_end"]), "ok" if tst.get("last_ok") else "FAILED or cut off; check STATUS.md for half-finished work"))),
                "FINISHED JOBS SINCE YOUR LAST CYCLE (job id, name, state, directory):", inbox or "(none)",
                "STEERING FROM MATTHIAS (overrides your plan where they conflict):", steering or "(none)", "---", ""])
            if launch(c, T, st, tst, header):
                cd["n"] += 1
                if inbox:
                    os.rename(inbox_path, os.path.join(tst["running"]["dir"], "inbox.txt"))
                if canary_mode:
                    st["canary"] = T
        # 4. wake-up job 24 h ahead (a second, explicit wake-up besides scrontab)
        if cfg.get("wake_job") and not ended:
            if st.get("wake_id"):
                sh(["scancel", str(st["wake_id"])], timeout=60)
            entry = os.path.join(c.main, "tools", "nat", "cron_entry.sh")
            rc, out = sh(["sbatch", "--parsable", "-q", "cron", "-C", "cron", "-A", cfg["accounts"]["cpu"], "-c", "1",
                          "-t", "00:30:00", "--begin=now+24hours", "-J", "nat-wake",
                          "-o", os.path.join(c.S, "logs", "wake-%j.out"), entry, "pulse"], env=slurm_env(), timeout=120)
            jid = out.strip().split(";")[0].splitlines()[-1] if out.strip() else ""
            st["wake_id"] = jid if (rc == 0 and jid.isdigit()) else None
        st["last_pulse"] = t
        snapshot = json.loads(json.dumps(st))
    sync_record(c, snapshot, jobs, t)


# ----------------------------------------------------------------------------- record sync and status
def status_text(c, st, jobs, t):
    cfg = c.cfg
    hours = (t - st.get("start", t)) / 3600.0
    running = [T for T in c.threads if st["threads"].get(T, {}).get("running")]
    paused = t < st.get("pause_until", 0)
    if hours >= cfg["end_after_h"]:
        head = "The run has ended (hour %.0f)." % hours
    elif os.path.exists(os.path.join(c.S, "PAUSE")):
        head = "Agents are paused by hand (state/PAUSE exists); compute jobs continue."
    elif paused:
        head = "Agents are paused until %s (usage limit); compute jobs continue." % iso(st["pause_until"])
    else:
        head = "Running: hour %.0f of %d, %d agent cycles active." % (hours, cfg["end_after_h"], len(running))
    L = ["# Status", "", head, "", "Written by the driver at %s. No model wrote this file." % iso(t), "",
         "| Thread | State | Cycles | Last cycle | Next | Jobs pending / running / finished | CPU node-hours | GPU node-hours | Current answer |",
         "|---|---|---|---|---|---|---|---|---|"]
    for T in c.threads:
        ts = st["threads"].get(T, {})
        state = "running" if ts.get("running") else ("waiting for inputs" if not ts.get("active", True) else "idle")
        mine = [d for d in jobs.values() if d["thread"] == T]
        cnt = (sum(1 for d in mine if d["state"] == "PENDING"), sum(1 for d in mine if d["state"] == "RUNNING"),
               sum(1 for d in mine if d["state"] in FINAL))
        last = "-" if not ts.get("last_end") else "%s %s" % (iso(ts["last_end"]), "ok" if ts.get("last_ok") else "failed")
        ans = first_line(os.path.join(c.wt(T), c.rdir(T), "ANSWER.md")).replace("|", "/")[:160]
        caps = thread_caps(c, T)
        L.append("| %s | %s | %d | %s | %s | %d / %d / %d | %.0f of %.0f | %.0f of %.0f | %s |" % (
            T, state, ts.get("cycles", 0), last, next_hint(c, T) if ts.get("cycles") else "-", cnt[0], cnt[1], cnt[2],
            used_hours(jobs, "cpu", T), caps["cpu"], used_hours(jobs, "gpu", T), caps["gpu"], ans))
    usd = st.get("usd", {})
    L += ["", "Node-hours, all threads: CPU %.0f of %.0f, GPU %.0f of %.0f." % (
        used_hours(jobs, "cpu"), cfg["budget"]["cpu_node_hours"], used_hours(jobs, "gpu"), cfg["budget"]["gpu_node_hours"]),
        "Agent cost estimate: %.0f USD-equivalent today, %.0f in total (client-side estimate, not a bill)." % (
            usd.get("today", 0), usd.get("total", 0)), ""]
    return "\n".join(L)


def sync_record(c, st, jobs, t):
    """Copy each thread's record directory from its branch into main, write STATUS.md, commit, push."""
    g = ["git", "-C", c.main]
    for T in c.threads:
        sh(g + ["checkout", c.branch(T), "--", c.rdir(T)])
    exp = os.path.join(c.main, "experiment")
    open(os.path.join(exp, "STATUS.md"), "w").write(status_text(c, st, jobs, t))
    try:
        open(os.path.join(exp, "STEERING.md"), "w").write(open(os.path.join(c.W, "STEERING.md")).read())
    except IOError:
        pass
    sh(g + ["add", "-A", "--", "experiment"])
    if sh(g + ["diff", "--cached", "--quiet"])[0] != 0:
        sh(g + ["commit", "-q", "-m", "pulse %s: record and status" % iso(t)])
    if c.cfg.get("push", True):
        rc, out = sh(g + ["for-each-ref", "--format=%(refname:short)", "refs/heads/" + c.cfg["branch_prefix"]])
        refs = [r for r in out.split() if r] or [c.cfg["main_branch"]]
        rc, out = sh(g + ["push", "-q", "origin"] + refs, timeout=300)
        if rc:
            c.log("push failed, retrying branch by branch: " + out.strip()[:300])
            for r in refs:
                rc, out = sh(g + ["push", "-q", "origin", r], timeout=120)
                if rc:
                    c.log("push of %s failed: %s" % (r, out.strip()[:200]))


def cmd_status(c, a):
    st = read_json(os.path.join(c.S, "state.json"), {"threads": {}})
    print(status_text(c, st, read_json(jobs_path(c), {}), now()))


def cmd_loop(c, a):
    while True:
        sh([sys.executable, os.path.abspath(__file__), "pulse"])
        time.sleep(a.interval)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd")
    sp.add_parser("init")
    sp.add_parser("pulse")
    sp.add_parser("status")
    p = sp.add_parser("loop"); p.add_argument("--interval", type=int, default=3600)
    p = sp.add_parser("cycle"); p.add_argument("thread"); p.add_argument("cycledir")
    p = sp.add_parser("submit")
    p.add_argument("--thread", required=True); p.add_argument("--name", required=True)
    p.add_argument("--node", choices=["cpu", "gpu"], default="cpu"); p.add_argument("--qos", default="regular")
    p.add_argument("--time", required=True); p.add_argument("--nodes", type=int, default=1)
    p.add_argument("--cpus", type=int, default=0); p.add_argument("--gpus", type=int, default=0)
    p.add_argument("--mem"); p.add_argument("--after"); p.add_argument("--run-dir"); p.add_argument("script")
    p = sp.add_parser("bundle")
    p.add_argument("--thread", required=True); p.add_argument("--name", required=True)
    p.add_argument("--layout", required=True); p.add_argument("--build", default="baseline")
    p.add_argument("--runs", required=True); p.add_argument("--time", required=True)
    p.add_argument("--after"); p.add_argument("--force", action="store_true")
    p = sp.add_parser("jobs"); p.add_argument("--thread")
    p = sp.add_parser("runs"); p.add_argument("--thread", required=True); p.add_argument("--name")
    p = sp.add_parser("cancel"); p.add_argument("--thread", required=True); p.add_argument("jobid")
    p = sp.add_parser("build"); p.add_argument("--thread", required=True); p.add_argument("--worktree", default=".")
    p.add_argument("--gpu", action="store_true")
    p = sp.add_parser("worktree"); p.add_argument("action", choices=["add", "remove"])
    p.add_argument("--thread", required=True); p.add_argument("--task", required=True)
    a = ap.parse_args()
    if not a.cmd:
        ap.print_help()
        return
    c = Ctx()
    if a.cmd != "init" and not os.path.isdir(c.S):
        sys.exit("work directory %s is not initialized; run `nat.py init` first" % c.W)
    globals()["cmd_" + a.cmd](c, a)


if __name__ == "__main__":
    main()
