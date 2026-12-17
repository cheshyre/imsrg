#!/usr/bin/env python3
"""Mock test of tools/nat/nat.py with a fake `claude` and fake Slurm tools.

Usage: python3 tools/nat/test_mock.py [tmpdir]
Runs the driver through a simulated run: launches, record sync, usage-limit pause and probe,
failure backoff, activation, budget and queue refusals, bundles, the push guard, and the end.
Prints one line per check and exits non-zero if any check fails.
"""
import json, os, shutil, signal, subprocess, sys, time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
TMP = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else "/tmp/nat-mock-test"
MOCK = os.path.join(REPO, "tools", "nat", "mock")
FAILS = []
T0 = 1797580800  # 2026-12-18T08:00Z


def run(cmd, cwd=None, env=None, check=False):
    p = subprocess.run(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    if check and p.returncode:
        sys.exit("command failed: %s\n%s" % (" ".join(cmd), p.stdout))
    return p.returncode, p.stdout


def check(name, cond, detail=""):
    print("%-4s %s%s" % ("ok" if cond else "FAIL", name, ("  [" + str(detail) + "]") if (detail and not cond) else ""))
    if not cond:
        FAILS.append(name)


class Sim(object):
    def __init__(self, name, launcher):
        self.root = os.path.join(TMP, name)
        self.W = os.path.join(self.root, "W")
        self.db = os.path.join(self.root, "db")
        os.makedirs(self.db)
        self.cfg_path = os.path.join(self.root, "config.json")
        cfg = json.load(open(os.path.join(REPO, "experiment", "framework", "config.json")))
        cfg.update(workdir=self.W, repo_url=os.path.join(TMP, "origin.git"), launcher=launcher)
        json.dump(cfg, open(self.cfg_path, "w"))
        self.cfg = cfg
        self.nat = os.path.join(self.W, "main", "tools", "nat", "nat.py")

    def env(self, t, **extra):
        e = dict(os.environ)
        e.update(PATH=MOCK + os.pathsep + e["PATH"], MOCK_DB=self.db, NAT_CONFIG=self.cfg_path, NAT_NOW=str(int(t)),
                 NAT_CLAUDE_BIN=os.path.join(MOCK, "claude"), USER=e.get("USER", "tester"))
        e.update(extra)
        return e

    def nat_cmd(self, t, *args, **extra):
        nat = self.nat if os.path.exists(self.nat) else os.path.join(REPO, "tools", "nat", "nat.py")
        return run([sys.executable, nat] + list(args), env=self.env(t, **extra))

    def state(self):
        return json.load(open(os.path.join(self.W, "state", "state.json")))

    def set(self, name, value):
        open(os.path.join(self.db, name), "w").write(value)

    def wait_cycles(self, timeout=60):
        end = time.time() + timeout
        while time.time() < end:
            st = self.state()
            busy = [T for T, d in st["threads"].items() if d.get("running") and d["running"].get("pid")
                    and not os.path.exists(os.path.join(d["running"]["dir"], "done.json"))]
            if not busy:
                return True
            time.sleep(0.2)
        return False

    def pulse(self, hours):
        rc, out = self.nat_cmd(T0 + hours * 3600, "pulse")
        if rc:
            print(out)
        return rc

    def cycles(self):
        return dict((T, d.get("cycles", 0)) for T, d in self.state()["threads"].items())

    def calls(self):
        p = os.path.join(self.db, "claude_calls.log")
        return open(p).read().split("\n")[:-1] if os.path.exists(p) else []


def make_origin():
    """A bare origin holding the working tree of this checkout (committed or not) as nat-experiment/main."""
    seed = os.path.join(TMP, "seed")
    run(["git", "clone", "-q", REPO, seed], check=True)
    rc, out = run(["git", "-C", REPO, "status", "--porcelain", "--untracked-files=all"])
    for line in out.splitlines():
        path = line[3:].strip().strip('"')
        src, dst = os.path.join(REPO, path), os.path.join(seed, path)
        if os.path.isfile(src):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
    run(["git", "-C", seed, "checkout", "-q", "-B", "nat-experiment/main"], check=True)
    run(["git", "-C", seed, "add", "-A"], check=True)
    run(["git", "-C", seed, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "seed", "--allow-empty"], check=True)
    run(["git", "clone", "-q", "--bare", seed, os.path.join(TMP, "origin.git")], check=True)


def main():
    if os.path.exists(TMP):
        shutil.rmtree(TMP)
    os.makedirs(TMP)
    make_origin()
    origin = os.path.join(TMP, "origin.git")
    s = Sim("a", "local")
    threads = list(s.cfg["threads"])

    # --- init
    rc, out = s.nat_cmd(T0, "init")
    check("init runs", rc == 0, out)
    check("init: one checkout per thread", all(os.path.isdir(os.path.join(s.W, "threads", T, "lead", "experiment")) for T in threads))
    check("init: push guard installed", os.access(os.path.join(s.W, "main", ".git", "hooks", "pre-push"), os.X_OK))
    rc, out = s.nat_cmd(T0, "init")
    check("init twice is harmless", rc == 0, out)

    # --- first tick: level-1 threads start, waiting threads and the director do not
    s.set("claude_sleep", "3")
    check("pulse 1", s.pulse(0) == 0)
    c = s.cycles()
    check("tick 1 launches Q1, Q3, Q4, D1, D2", all(c[T] == 1 for T in ("Q1", "Q3", "Q4", "D1", "D2")), c)
    check("tick 1 leaves Q2, Q5, director alone", all(c[T] == 0 for T in ("Q2", "Q5", "director")), c)
    s.pulse(0.5)
    check("no second launch while a cycle runs", s.cycles() == c, s.cycles())
    check("cycles finish", s.wait_cycles())
    s.set("claude_sleep", "0")
    st = s.state()
    check("wake-up job submitted", bool(st.get("wake_id")))
    wake1 = st.get("wake_id")

    # --- second tick: results, job flow, record sync, push
    check("pulse 2", s.pulse(1) == 0)
    st = s.state()
    check("finished cycles are recorded as ok", all(st["threads"][T].get("last_ok") for T in ("Q1", "Q3", "Q4", "D1", "D2")))
    check("cost estimate is summed", abs(st["usd"]["total"] - 7.5) < 1e-6, st["usd"])
    jobs = json.load(open(os.path.join(s.W, "state", "jobs.json")))
    check("a job submitted inside a cycle is in the ledger", len(jobs) == 1 and list(jobs.values())[0]["name"] == "nat-Q1-mock", jobs)
    check("the finished job wakes its thread only", s.cycles()["Q1"] == 2 and s.cycles()["Q3"] == 1, s.cycles())
    check("the job list reached the prompt", "nat-Q1-mock COMPLETED" in open(os.path.join(s.W, "state", "cycles", "Q1", "0002", "prompt.md")).read())
    check("wake-up job re-armed", st.get("wake_id") and st["wake_id"] != wake1 and
          json.load(open(os.path.join(s.db, "jobs", str(wake1)))).get("cancelled"))
    s.wait_cycles()
    main_status = open(os.path.join(s.W, "main", "experiment", "STATUS.md")).read()
    check("STATUS.md lists every thread", all(("| %s |" % T) in main_status for T in threads))
    check("thread record is copied into main", os.path.exists(os.path.join(s.W, "main", "experiment", "threads", "Q3", "ANSWER.md")))
    rc, out = run(["git", "-C", origin, "log", "--oneline", "-3", "nat-experiment/main"])
    check("main is pushed with the pulse commit", "pulse" in out, out)
    rc, out = run(["git", "-C", origin, "log", "--oneline", "-2", "nat-experiment/Q3"])
    check("thread branches are pushed", rc == 0 and "Q3 cycle 1" in out, out)

    # --- usage limit: pause, single probe, longer pause, recovery
    s.set("claude_mode", "limit")
    s.pulse(10)                       # max gap passed: every active thread is due, the director too
    c10 = s.cycles()
    check("after 8 quiet hours every active thread is called", all(c10[T] >= 2 for T in ("Q3", "Q4", "D1", "D2")) and c10["director"] == 1, c10)
    s.wait_cycles()
    s.pulse(11)
    st = s.state()
    check("limit hit pauses all launches for 60 minutes", st.get("pause_minutes") == 60 and st["pause_until"] == T0 + 12 * 3600, st.get("pause_until"))
    check("no launch in the tick that saw the limit", s.cycles() == c10, s.cycles())
    s.pulse(11.5)
    check("no launch during the pause", s.cycles() == c10)
    s.pulse(12.1)
    c12 = s.cycles()
    check("after the pause exactly one probe cycle starts", sum(c12.values()) == sum(c10.values()) + 1, c12)
    s.wait_cycles()
    s.pulse(13.1)
    st = s.state()
    check("a failed probe doubles the pause", st.get("pause_minutes") == 120, st.get("pause_minutes"))
    check("the probe's failure launches nothing else", s.cycles() == c12)
    s.set("claude_mode", "ok")
    s.pulse(15.2)
    c15 = s.cycles()
    check("second probe starts after the longer pause", sum(c15.values()) == sum(c12.values()) + 1, c15)
    s.wait_cycles()
    s.pulse(16.2)
    st = s.state()
    check("a good probe ends the pause", st.get("pause_minutes") == 0 and not st.get("canary"))
    check("all other threads resume in the same tick", sum(s.cycles().values()) >= sum(c15.values()) + 4, s.cycles())
    s.wait_cycles()

    # --- the limit message arriving as a normal answer
    s.pulse(17.2); s.wait_cycles()
    s.set("claude_mode_Q4", "softlimit")
    s.pulse(26); s.wait_cycles(); s.pulse(27)
    st = s.state()
    check("limit text in a one-turn answer counts as a limit", st.get("pause_minutes") == 60, st.get("pause_minutes"))
    os.remove(os.path.join(s.db, "claude_mode_Q4"))
    s.pulse(28.1); s.wait_cycles(); s.pulse(29.1); s.wait_cycles()
    check("recovered again", s.state().get("pause_minutes") == 0)

    # --- ordinary failure: backoff per thread, no global pause
    s.set("claude_mode_D2", "fail")
    s.pulse(38); s.wait_cycles(); s.pulse(39); s.wait_cycles()
    st = s.state()
    check("an ordinary failure sets no global pause", st.get("pause_minutes", 0) == 0)
    check("the failed thread is marked", st["threads"]["D2"].get("last_ok") is False and st["threads"]["D2"].get("fails", 0) >= 1)
    d2 = s.cycles()["D2"]
    retry = st["threads"]["D2"]["retry_after"]
    s.pulse((retry - T0) / 3600.0 - 0.05)
    check("no retry before the backoff ends", s.cycles()["D2"] == d2)
    os.remove(os.path.join(s.db, "claude_mode_D2"))
    s.pulse((retry - T0) / 3600.0 + 0.8); s.wait_cycles()
    check("retry after the backoff", s.cycles()["D2"] == d2 + 1, s.cycles()["D2"])

    # --- a cycle that dies without a trace
    s.set("claude_sleep_Q3", "30")
    s.set("next_Q3", "asap")
    h = 50.0
    s.pulse(h)
    run_q3 = s.state()["threads"]["Q3"].get("running")
    if run_q3:
        try:
            os.killpg(run_q3["pid"], signal.SIGKILL)
        except OSError:
            pass
    os.remove(os.path.join(s.db, "claude_sleep_Q3"))
    s.wait_cycles(5)
    s.pulse(h + 1)
    st = s.state()
    check("a killed cycle is detected and marked failed", bool(run_q3) and st["threads"]["Q3"].get("last_ok") is False)
    s.wait_cycles()

    # --- activation: by the director's file and by the clock
    act = os.path.join(s.W, "threads", "director", "lead", "experiment", "director", "ACTIVATE")
    open(act, "w").write("Q2\n")
    s.pulse(55); s.wait_cycles()
    check("the director's ACTIVATE file starts Q2", s.state()["threads"]["Q2"]["active"] and s.cycles()["Q2"] == 1)
    check("Q5 still waits", not s.state()["threads"]["Q5"]["active"])
    s.pulse(121); s.wait_cycles()
    check("Q5 starts by itself at hour 120", s.state()["threads"]["Q5"]["active"] and s.cycles()["Q5"] == 1)

    # --- uncommitted work is kept by the driver
    s.set("claude_commit_Q4", "no")
    s.pulse(122); s.wait_cycles(); s.pulse(123); s.wait_cycles()
    rc, out = run(["git", "-C", os.path.join(s.W, "threads", "Q4", "lead"), "status", "--porcelain", "--", "experiment/threads/Q4"])
    check("the driver commits a record the agent left uncommitted", out.strip() == "", out)

    # --- submit refusals
    q1 = os.path.join(s.W, "threads", "Q1", "lead")
    job = os.path.join(q1, "mockrun", "job.sh")
    t = T0 + 124 * 3600
    def submit(*args, **kw):
        return s.nat_cmd(kw.get("t", t), "submit", *args)
    rc, out = submit("--thread", "Q1", "--name", "x", "--time", "01:00", job)
    check("refuses HH:MM time limits", rc != 0 and "HH:MM:SS" in out, out)
    rc, out = submit("--thread", "Q1", "--name", "x", "--time", "00:10:00", "--qos", "debug", job)
    check("refuses the debug QOS", rc != 0 and "not allowed" in out, out)
    rc, out = submit("--thread", "D1", "--name", "x", "--time", "48:00:00", "--nodes", "2", job)
    check("refuses a job beyond the thread's node-hours", rc != 0 and "node-hours" in out, out)
    rc, out = submit("--thread", "nope", "--name", "x", "--time", "01:00:00", job)
    check("refuses an unknown thread", rc != 0)
    rc, out = submit("--thread", "Q1", "--name", "x", "--time", "49:00:00", job)
    check("refuses more than 48 hours", rc != 0)
    rc, out = submit("--thread", "Q1", "--name", "late", "--time", "01:00:00", job, t=T0 + 205 * 3600)
    check("refuses new jobs after the freeze", rc != 0 and "frozen" in out, out)
    rc, out = submit("--thread", "Q1", "--name", "ok1", "--time", "02:00:00", "--after", "1000", job)
    sb = open(os.path.join(s.db, "sbatch.log")).read().splitlines()[-1]
    check("accepts a valid job", rc == 0 and out.strip().isdigit(), out)
    check("dependencies carry --kill-on-invalid-dep", "--kill-on-invalid-dep=yes" in sb and "afterok:1000" in sb, sb)
    check("job names carry the thread prefix", "-J nat-Q1-ok1" in sb and "-A m5410 -C cpu -q regular" in sb, sb)
    rc, out = submit("--thread", "Q1", "--name", "g1", "--time", "02:00:00", "--node", "gpu", "--qos", "shared", "--gpus", "1", job)
    sb = open(os.path.join(s.db, "sbatch.log")).read().splitlines()[-1]
    check("GPU shared job uses the GPU account", rc == 0 and "-A m5410_g -C gpu -q shared" in sb and "--gpus 1" in sb, sb)
    over = os.path.join(s.W, "threads", "director", "lead", "experiment", "director", "BUDGET.json")
    json.dump({"D1": {"cpu": 500}}, open(over, "w"))
    rc, out = submit("--thread", "D1", "--name", "big", "--time", "48:00:00", "--nodes", "2", job)
    check("the director's BUDGET.json raises a thread's cap", rc == 0, out)
    rc, out = s.nat_cmd(t, "cancel", "--thread", "Q3", out.strip())
    check("a thread cannot cancel another thread's job", rc != 0)

    # --- bundles
    fake_bin = os.path.join(s.root, "imsrg++")
    open(fake_bin, "w").write("#!/bin/bash\n")
    runs = os.path.join(s.root, "runs.txt")
    open(runs, "w").write("# comment\nO16_e8_a emax=8 A=16 scratch=AUTO\nO16_e8_b emax=8 A=16\nO16_e8_c emax=8 A=16 intfile=mine\n")
    rc, out = s.nat_cmd(t, "bundle", "--thread", "Q4", "--name", "set1", "--layout", "cpu-16x8", "--build", fake_bin,
                        "--runs", runs, "--time", "01:00:00")
    base = os.path.join(s.W, "runs", "Q4", "set1")
    script = open(os.path.join(base, "job_000.sh")).read() if os.path.exists(os.path.join(base, "job_000.sh")) else ""
    check("bundle submits", rc == 0 and "3 runs in 1 jobs" in out, out)
    check("bundle pins runs to separate cores with their hyperthreads", "taskset -c 0-7,128-135" in script and "taskset -c 8-15,136-143" in script)
    check("bundle fills scratch=AUTO and file names", os.path.isdir(os.path.join(base, "O16_e8_a", "scr")) and
          ("scratch=" + os.path.join(base, "O16_e8_a", "scr")) in script and "intfile=O16_e8_b flowfile=O16_e8_b.flow" in script
          and script.count("intfile=") == 3)
    check("bundle script is valid bash", run(["bash", "-n", os.path.join(base, "job_000.sh")])[0] == 0)
    open(os.path.join(base, "O16_e8_a", "rc"), "w").write("0\n")
    rc, out = s.nat_cmd(t, "bundle", "--thread", "Q4", "--name", "set1", "--layout", "cpu-16x8", "--build", fake_bin,
                        "--runs", runs, "--time", "01:00:00")
    check("bundle skips finished runs", "2 runs in 1 jobs" in out, out)
    rc, out = s.nat_cmd(t, "runs", "--thread", "Q4", "--name", "set1")
    check("runs lists states", "O16_e8_a done" in out and "O16_e8_b pending" in out, out)
    rc, out = s.nat_cmd(t, "bundle", "--thread", "Q4", "--name", "set2", "--layout", "nope", "--build", fake_bin, "--runs", runs, "--time", "01:00:00")
    check("bundle refuses an unknown layout", rc != 0)
    rc, out = s.nat_cmd(t, "bundle", "--thread", "Q1", "--name", "gset", "--layout", "gpu-shared-4x4", "--build", fake_bin,
                        "--runs", runs, "--time", "00:45:00")
    gbase = os.path.join(s.W, "runs", "Q1", "gset")
    outer = open(os.path.join(gbase, "job_000.sh")).read() if os.path.exists(os.path.join(gbase, "job_000.sh")) else ""
    inner = open(os.path.join(gbase, "job_000.inner.sh")).read() if os.path.exists(os.path.join(gbase, "job_000.inner.sh")) else ""
    sb = open(os.path.join(s.db, "sbatch.log")).read().splitlines()[-1]
    check("GPU bundle: runs start inside one srun step with the GPU", rc == 0 and "srun -n1 -c32 --gpus=1 bash" in outer
          and "taskset" not in inner and inner.count("OMP_NUM_THREADS=4 ") == 3 and "wait" in inner, out)
    check("GPU bundle goes to a shared GPU slot on the GPU account", "-A m5410_g -C gpu -q shared" in sb and "-c 32 --gpus 1" in sb
          and sb.endswith("job_000.sh"), sb)
    check("GPU bundle scripts are valid bash", run(["bash", "-n", os.path.join(gbase, "job_000.sh")])[0] == 0
          and run(["bash", "-n", os.path.join(gbase, "job_000.inner.sh")])[0] == 0)

    # --- push guard
    g = ["git", "-C", q1]
    rc, out = run(g + ["push", "origin", "HEAD:refs/heads/other-branch"])
    check("push to a branch outside nat-experiment/ is refused", rc != 0 and "outside nat-experiment" in out, out)
    rc, out = run(g + ["push", "origin", ":nat-experiment/Q1"])
    check("deleting a branch is refused", rc != 0, out)
    rc, out = run(g + ["push", "origin", "nat-experiment/Q1"])
    check("push of the thread's own branch works", rc == 0, out)
    rc, out = run(["git", "-C", origin, "branch", "--list", "other-branch"])
    check("origin has no foreign branch", out.strip() == "")

    # --- manual pause
    open(os.path.join(s.W, "state", "PAUSE"), "w").close()
    before = s.cycles()
    s.pulse(200)
    check("state/PAUSE stops new cycles", s.cycles() == before, s.cycles())
    check("STATUS.md says paused by hand", "paused by hand" in open(os.path.join(s.W, "main", "experiment", "STATUS.md")).read())
    os.remove(os.path.join(s.W, "state", "PAUSE"))
    s.pulse(201); s.wait_cycles()
    check("removing state/PAUSE resumes", sum(s.cycles().values()) > sum(before.values()), s.cycles())

    # --- status and end
    rc, out = s.nat_cmd(t, "status")
    check("status prints", rc == 0 and out.startswith("# Status"), out[:200])
    before = s.cycles()
    s.pulse(241)
    check("no launches after the end", s.cycles() == before)
    check("STATUS.md says the run has ended", "The run has ended" in open(os.path.join(s.W, "main", "experiment", "STATUS.md")).read())
    log = "\n".join(s.calls())
    check("every thread got at least one cycle", all((T + " ") in log for T in threads))

    # --- the Slurm launcher (agent cycles as cron-QOS jobs)
    s2 = Sim("b", "slurm-cron")
    rc, out = s2.nat_cmd(T0, "init")
    s2.pulse(0)
    st = s2.state()
    sb = open(os.path.join(s2.db, "sbatch.log")).read()
    check("slurm launcher submits agent cycles to the cron QOS", "-q cron -C cron" in sb and "-J nat-agent-Q1" in sb and "unset ${!SLURM_@}" in sb)
    check("slurm launcher records job ids", all(st["threads"][T]["running"].get("jobid") for T in ("Q1", "Q3", "Q4", "D1", "D2")))
    s2.pulse(1)
    st = s2.state()
    check("slurm launcher: finished cycle jobs are recorded as ok", all(st["threads"][T].get("last_ok") for T in ("Q3", "Q4", "D1", "D2")), st["threads"]["Q3"])
    s2.set("sbatch_fail", "1")
    c2 = s2.cycles()
    rc = s2.pulse(10)
    check("a failing sbatch does not crash the pulse or count a cycle", rc == 0 and s2.cycles() == c2, s2.cycles())

    print("\n%d checks failed%s" % (len(FAILS), (": " + "; ".join(FAILS)) if FAILS else ""))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
