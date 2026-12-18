#!/usr/bin/env python3
"""Generate one shared-qos job script per run from mset.sh, xform3.sh, crashF.runs."""
import re, os
T = "/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tasks/"
R = "/pscratch/sd/h/heinzm/nat-study/runs/D1/"
B = "/pscratch/sd/h/heinzm/nat-study/builds/%s/libsci-zen3/imsrg++"
BASE = "/pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++"
GATE = "/pscratch/sd/h/heinzm/nat-study/threads/D1/lead/experiment/threads/D1/tools/gate.py"
def args_from(path, old):
    d = {}
    for l in open(path):
        m = re.match(r"mkdir -p %s%s/(\S+) && echo '(.*)' > " % (R, old), l)
        if m: d[m.group(1)] = m.group(2)
    return d
mset = args_from(T + "D1-7-A/mset.sh", "mset")
xf = args_from(T + "D1-6-A/xform3.sh", "xform3")
crash = {}
for l in open(T + "D1-6-C/crashF.runs"):
    n, a = l.strip().split(" ", 1); crash[n] = a
# (set, run, args, old set, binary, cpus, threads, mem, time, E0, stack)
J = []
for r, e in (("X_B1_e10_s6", "-126.392345185"), ("Y_B1_e10_s6", "-126.417390051")):
    J.append(("xform3s", r, xf[r], "xform3", B % "916139d", 32, 16, "45G", "00:30:00", e, True))
for r, e in (("H_B1_e8_s6", "-126.392345185"), ("D1_e8_s4", "-121.742968581"), ("D1r_e8_s4", None), ("D1hr_e8_s4", None), ("S_nnlosat_B1_e8_s4", None)):
    J.append(("msets", r, mset[r], "mset", B % "43f9269", 32, 16, "25G", "00:30:00", e, True))
for r, e in (("Y_B1_e10_s6", "-126.417390051"), ("P_B1_e10_s6", None), ("T_B1_e10_s6", None)):
    J.append(("msets", r, mset[r], "mset", B % "43f9269", 32, 16, "45G", "00:30:00", e, True))
J.append(("msets", "X_B1_e14_s6", xf["X_B1_e14_s6"], "xform3", B % "43f9269", 64, 32, "95G", "01:30:00", "-126.392345185", True))
for r, c, t, m, tm in (("F_em1820_o16_B0_e10", 32, 16, "45G", "01:15:00"), ("F_em1820_o16_B0_e12", 64, 32, "80G", "02:00:00"), ("F_em1820_o16_B2_eb14_es12", 64, 32, "100G", "02:30:00")):
    J.append(("crashFs", r, crash[r], None, BASE, c, t, m, tm, None, False))
rows = []
for s, r, a, old, binp, cpus, thr, mem, tm, e0, stack in J:
    rd = R + s + "/" + r
    if old:
        a = a.replace(R + old + "/" + r, rd)
    a = re.sub(r"intfile=\S+", "intfile=" + r, a)
    a = re.sub(r"flowfile=\S+", "flowfile=" + r + ".flow", a) if "flowfile=" in a else a
    h, m_, sec = map(int, tm.split(":")); lim = h*3600 + m_*60 + sec - 120
    L = ["#!/bin/bash"]
    L.append("export OMP_STACKSIZE=1G" if stack else "# OMP_STACKSIZE is not set here: it comes from the submitting shell (route under test)")
    L.append("mkdir -p %s" % rd + (" %s/scr" % rd if "scratch=" in a else ""))
    L.append("cd %s" % rd)
    L.append("echo '%s' > args.txt" % a)
    L.append('echo "start $(date -u +%FT%TZ) $(hostname) job ${SLURM_JOB_ID:-none}" > run.info')
    L.append('echo "ulimit-s $(ulimit -s)" >> run.info')
    L.append('echo "OMP_STACKSIZE ${OMP_STACKSIZE:-unset}" >> run.info')
    L.append("OMP_NUM_THREADS=%d OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false timeout %d /usr/bin/time -v -o time.txt %s %s > out.txt 2>&1" % (thr, lim, binp, a))
    L.append("echo $? > rc")
    L.append('echo "end $(date -u +%FT%TZ)" >> run.info')
    L.append("python3 %s %s%s | tee gate.txt; exit ${PIPESTATUS[0]}" % (GATE, rd, " " + e0 if e0 else ""))
    fn = os.path.dirname(os.path.abspath(__file__)) + "/%s_%s.sh" % (s, r)
    open(fn, "w").write("\n".join(L) + "\n")
    rows.append((s, r, cpus, mem, tm, fn, a, binp))
import json; json.dump(rows, open(os.path.dirname(os.path.abspath(__file__)) + "/jobs.json", "w"))
