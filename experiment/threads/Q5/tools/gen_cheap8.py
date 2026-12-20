#!/usr/bin/env python3
"""Q5 cheaph (4 NNLOsat GPU densities, e_dens 8) and cheapr (32 e_big 8 readers). Never touches a dir with rc."""
import os, csv
W = "/pscratch/sd/h/heinzm/nat-study"
L = W + "/threads/Q5/lead/experiment/threads/Q5"
GB = "/pscratch/sd/h/heinzm/nat-prep/gpu/builds/gpu2/imsrg++"
BLD = {"p8b": W + "/builds/e8c2cef/libsci-zen3/imsrg++", "s8im": W + "/builds/43f9269/libsci-zen3/imsrg++"}
VAR = {"eta2": "eta_criterion=1e-2", "w1": "omega_norm_max=1.0", "ns": "omega_norm_max=50000"}
NUC = {"O16": "o16", "Ca40": "ca40"}
def rd(p): return open(p).read().strip()
def wr(d, s):
    os.makedirs(d, exist_ok=True); open(d + "/args.txt", "w").write(s + "\n")
def locked(d): return os.path.exists(d + "/rc")
def sub(args, new):
    return " ".join(new[w.split("=")[0]] if w.split("=")[0] in new else w for w in args.split())

# ---- cheaph
H = W + "/runs/Q5/cheaph"
h_ids = []
for v in ("eta2", "w1"):
    for n in NUC:
        i = "%s_NNLOsat_B0_e8_%s" % (n, v); h_ids.append(i); d = "%s/%s" % (H, i)
        if locked(d): continue
        a = rd("%s/runs/Q1/hard8gpu_%s/%s_NNLOsat_B0_ebig8_edens8/args.txt" % (W, n, n))
        wr(d, sub(a, {"intfile": "intfile=" + i, "flowfile": "flowfile=%s.flow" % i}) + " " + VAR[v])
def line(i):
    return ("( cd %s/%s && [ \"$(cat rc 2>/dev/null)\" = 0 ] || { echo \"start $(date -u +%%FT%%TZ) $(hostname) job ${SLURM_JOB_ID:-none}\" > run.info && "
            "OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false OMP_STACKSIZE=1G timeout 2h /usr/bin/time -v -o time.txt %s $(cat args.txt) > out.txt 2>&1; "
            "echo $? > rc; echo \"end $(date -u +%%FT%%TZ)\" >> run.info; } )" % (H, i, GB))
S = ["#!/bin/bash", "# Q5 cheaph: 4 NNLOsat e8 densities side by side (4 threads)"] + [line(i) + " &" for i in h_ids] + ["wait", "exit 0"]
os.makedirs(H, exist_ok=True)
open(H + "/all.inner.sh", "w").write("\n".join(S) + "\n")
open(H + "/all.sh", "w").write("#!/bin/bash\nsrun -n1 -c32 --gpus=1 bash %s/all.inner.sh\n" % H)

# ---- cheapr
R = W + "/runs/Q5/cheapr"
dens = []  # (interaction, nuc, variant, density dir)
for n in NUC:
    for v in ("eta2", "w1"): dens.append(("nnlosat", n, v, "%s/%s_NNLOsat_B0_e8_%s" % (H, n, v)))
    for v in ("w1", "ns"): dens.append(("em1820", n, v, "%s/runs/Q5/cheapd/%s_EM1820_B0_e8_%s" % (W, n, v)))
rows, ids, miss = [], [], []
for es in (8, 6):
    for inter, n, v, dd in dens:
        for B in ("B4", "B5"):
            nl = NUC[n]
            if es == 8: pset, pn = "s8im", "%s_%s_%s_eb8_ed8_es8" % (inter, nl, B)
            else: pset, pn = "p8b", "%s_%s_%s_eb8_es6" % (inter, nl, B)
            pd = "%s/runs/Q2/%s/%s" % (W, pset, pn)
            i = "%s_%s_%s_eb8_es%d_%s" % (inter, nl, B, es, v)
            if not os.path.exists(pd + "/args.txt"): miss.append(pd); continue
            dfile = "%s/%s_Rank0_OBDM.dat" % (dd, os.path.basename(dd))
            a = sub(rd(pd + "/args.txt"), {"NAT_density_file": "NAT_density_file=" + dfile, "intfile": "intfile=" + i, "flowfile": "flowfile=%s.flow" % i})
            d = "%s/%s" % (R, i)
            if not locked(d): wr(d, a)
            ids.append((i, pset)); rows.append((i, pset, pn, pd, BLD[pset]))
with open(L + "/data/cheap8_pairs.csv", "w") as f:
    w = csv.writer(f); w.writerow(["run", "partner_set", "partner_run", "partner_dir", "build"]); w.writerows(rows)
hdr = """#!/bin/bash
# set cheapr, %d runs, 16 at a time with 8 threads (two rounds), partner build per run (tools/gen_cheap8.py)
export OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false OMP_STACKSIZE=1G
export OMP_STACKSIZE=1G
one() {
  cd %s/$1 || return
  [ "$(cat rc 2>/dev/null)" = 0 ] && return
  case $1 in *_es8_*) B=%s;; *) B=%s;; esac
  f=$(tr ' ' '\\n' < args.txt | sed -n 's/^NAT_density_file=//p')
  if [ -n "$f" ] && [ ! -s "$f" ]; then echo "$1: density missing: $f"; echo 97 > rc; return 1; fi
  echo "start $(date -u +%%FT%%TZ) $(hostname) job $SLURM_JOB_ID" > run.info
  /usr/bin/time -v -o time.txt $B $(cat args.txt) > out.txt 2>&1; echo $? > rc
  echo "end $(date -u +%%FT%%TZ)" >> run.info
}
export -f one
""" % (len(ids), R, BLD["s8im"], BLD["p8b"])
open(R + "/all.sh", "w").write(hdr + "printf '%s\\n' " + " ".join(i for i, _ in ids) + " | xargs -P 16 -I{} bash -c 'one {}'\n")
print(len(h_ids), "cheaph;", len(ids), "cheapr; missing partners:", miss)
