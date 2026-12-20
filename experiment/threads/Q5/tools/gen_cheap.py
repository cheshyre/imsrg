#!/usr/bin/env python3
"""Generate Q5 cheapd (GPU densities) and cheapb (CPU NAT runs) run dirs and scripts. Never touches a dir with rc."""
import os
W = "/pscratch/sd/h/heinzm/nat-study"
GB = "/pscratch/sd/h/heinzm/nat-prep/gpu/builds/gpu2/imsrg++"
CB = W + "/builds/43f9269/libsci-zen3/imsrg++"
VAR = {"eta2": "eta_criterion=1e-2", "eta3": "eta_criterion=1e-3",
       "w1": "omega_norm_max=1.0", "ns": "omega_norm_max=50000"}
NUC = {"O16": "o16", "Ca40": "ca40"}

def rd(p): return open(p).read().strip()
def wr(d, s):
    os.makedirs(d, exist_ok=True)
    open(d + "/args.txt", "w").write(s + "\n")
def locked(d): return os.path.exists(d + "/rc")
def sub(args, old, new):
    out = []
    for w in args.split():
        k = w.split("=")[0]
        out.append(new[k] if k in new else w)
    return " ".join(out)

# ---- cheapd
D = W + "/runs/Q5/cheapd"
def dsrc(n, e):
    return W + ("/runs/Q1/d8gpu/%s_EM1820_B0_ebig8_edens8" % n if e == 8
                else "/runs/Q1/d10/%s_EM1820_B0_ebig10_edens10" % n)
def did(n, e, v): return "%s_EM1820_B0_e%d_%s" % (n, e, v)
d_runs = []  # (id, e)
for e, vs in ((8, ["eta2", "eta3", "w1", "ns"]), (10, None)):
    if e == 8:
        for v in vs:
            for n in NUC: d_runs.append((n, e, v))
for v in ("eta2", "eta3", "w1"):
    for n in ("O16", "Ca40"): d_runs.append((n, 10, v))
for n, e, v in d_runs:
    i = did(n, e, v); d = "%s/%s" % (D, i)
    if locked(d): continue
    a = rd(dsrc(n, e) + "/args.txt")
    a = sub(a, None, {"intfile": "intfile=" + i, "flowfile": "flowfile=%s.flow" % i})
    wr(d, a + " " + VAR[v])

def line(i, e, thr, tmo):
    return ("( cd %s/%s && [ \"$(cat rc 2>/dev/null)\" = 0 ] || { echo \"start $(date -u +%%FT%%TZ) $(hostname) job ${SLURM_JOB_ID:-none}\" > run.info && "
            "OMP_NUM_THREADS=%d OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false OMP_STACKSIZE=1G timeout %s /usr/bin/time -v -o time.txt %s $(cat args.txt) > out.txt 2>&1; "
            "echo $? > rc; echo \"end $(date -u +%%FT%%TZ)\" >> run.info; } )" % (D, i, thr, tmo, GB))
L = ["#!/bin/bash", "# Q5 cheapd: e8 runs 4 side by side (4 threads), then e10 one at a time (16 threads)"]
for batch in (("eta2", "eta3"), ("w1", "ns")):
    ids = [did(n, 8, v) for v in batch for n in NUC]
    for i in ids: L.append(line(i, 8, 4, "2h") + " &")
    L.append("wait")
for v in ("eta2", "eta3", "w1"):
    for n in ("O16", "Ca40"): L.append(line(did(n, 10, v), 10, 16, "4h"))
L.append("exit 0")
os.makedirs(D, exist_ok=True)
open(D + "/all.inner.sh", "w").write("\n".join(L) + "\n")
open(D + "/all.sh", "w").write("#!/bin/bash\nsrun -n1 -c32 --gpus=1 bash %s/all.inner.sh\n" % D)

# ---- cheapb
B = W + "/runs/Q5/cheapb"
b_ids = []
for es in (8, 6):
    for v in ("eta2", "eta3", "w1"):
        for n in ("O16", "Ca40"):
            for bs in ("B4", "B5"):
                for ed in (8, 10):
                    if v == "w1" and (bs != "B5" or es != 8): continue
                    b_ids.append((n, bs, ed, es, v))
for n, bs, ed, es, v in b_ids:
    nl = NUC[n]
    i = "em1820_%s_%s_eb14_ed%d_es%d_%s" % (nl, bs, ed, es, v)
    d = "%s/%s" % (B, i)
    if locked(d): continue
    src = "%s/runs/Q2/%s/em1820_%s_%s_eb14_ed%d_es%d/args.txt" % (W, "p14o" if nl == "o16" else "p14ca", nl, bs, ed, es)
    dd = did(n, ed, v)
    a = sub(rd(src), None, {"NAT_density_file": "NAT_density_file=%s/%s/%s_Rank0_OBDM.dat" % (D, dd, dd),
                            "intfile": "intfile=" + i, "flowfile": "flowfile=%s.flow" % i})
    wr(d, a)
names = ["em1820_%s_%s_eb14_ed%d_es%d_%s" % (NUC[n], bs, ed, es, v) for n, bs, ed, es, v in b_ids]
s = open(W + "/runs/Q2/p14o/a.sh").read().split("\n")
hdr = "\n".join(s[:14]).replace("/runs/Q2/p14o/", "/runs/Q5/cheapb/").replace("set p14o, 6 runs", "set cheapb, %d runs" % len(names)).replace("(tools/gen_shared.py)", "(tools/gen_cheap.py)").replace("3 at a time with 21 threads", "4 at a time with 32 threads").replace("OMP_NUM_THREADS=21", "OMP_NUM_THREADS=32")
tail = "export -f one; export B\nprintf '%s\\n' " + " ".join(names) + " | xargs -P 4 -I{} bash -c 'one {}'\n"
open(B + "/all.sh", "w").write(hdr + "\n" + tail)
