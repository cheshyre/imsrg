#!/usr/bin/env python3
"""Generate Q5 set trunc: 3 writers (matrix of the B2 emax14 NAT basis) + 18 readers (B4/B5 from truncated B2 densities). Submits nothing; never touches a dir with rc."""
import os
W = "/pscratch/sd/h/heinzm/nat-study"
P = W + "/products/Q1/densities"
CB = W + "/builds/43f9269/libsci-zen3/imsrg++"
T = W + "/runs/Q5/trunc"
NL = {"O16": "o16", "Ca40": "ca40", "Ca48": "ca48"}

def rd(p): return open(p).read().strip()
def locked(d): return os.path.exists(d + "/rc")
def wr(d, s):
    os.makedirs(d, exist_ok=True); open(d + "/args.txt", "w").write(s + "\n")
def sub(args, new, drop=()):
    out, seen = [], set()
    for w in args.split():
        k = w.split("=")[0]
        if k in drop: continue
        out.append(new[k] if k in new else w); seen.add(k)
    for k, v in new.items():
        if k not in seen: out.append(v)
    return " ".join(out)

def wid(n): return "w_%s_B2_eb14" % NL[n]
def wmat(n): return "%s/%s/%s_Rank0C.mat" % (T, wid(n), wid(n))
os.makedirs(T, exist_ok=True)
writers = []
for n in NL:
    i = wid(n); writers.append(i)
    if locked(T + "/" + i): continue
    src = rd("%s/%s_EM1820_B2_ebig14_edens8/input.txt" % (P, n)).split("\n")[1]  # line 2 = argument line
    a = sub(src, {"emax_imsrg": "emax_imsrg=4", "write_omega": "write_omega=true",
                  "intfile": "intfile=" + i, "flowfile": "flowfile=%s.flow" % i}, drop=("compute_obdm",))
    wr(T + "/" + i, a)

readers = []
for tb, ess in ((8, (8, 6)), (10, (8, 6))):  # es 8 first, then es 6
    pass
combos = [(es, tb) for es in (8, 6) for tb in (8, 10) if not (tb == 8 and es == 8)]
for es, tb in combos:
    for b in ("B4", "B5"):
        for n in NL:
            i = "em1820_%s_%s_eb14_tb%d_es%d" % (NL[n], b, tb, es)
            readers.append(i)
            if locked(T + "/" + i): continue
            q4 = "%s/runs/Q4/b45/em1820_%s_%s_d10_eb14_es%d/args.txt" % (W, NL[n], "B4" if b == "B4" else "B5h", es)
            dens = "%s/%s_EM1820_B2_ebig14_edens%d/%s_EM1820_B2_ebig14_edens%d_Rank0_OBDM.dat" % (P, n, tb, n, tb)
            a = sub(rd(q4), {"NAT_density_file": "NAT_density_file=" + dens,
                             "NAT_density_transform": "NAT_density_transform=" + wmat(n),
                             "NAT_density_emax": "NAT_density_emax=14",
                             "intfile": "intfile=" + i, "flowfile": "flowfile=%s.flow" % i})
            wr(T + "/" + i, a)

# order: es 8 (tb10), then es 6 (tb8, tb10)
L = ["#!/bin/bash",
     "# set trunc: 3 writers, then 18 readers; 4 at a time with 32 threads, build 43f9269 (tools/gen_trunc.py)",
     "export OMP_NUM_THREADS=32 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false OMP_STACKSIZE=1G",
     "B=" + CB,
     'grep -q "EHF = -104.7160805" %s/builds/43f9269/CHECK && grep -q "Core Energy = -142.649636" %s/builds/43f9269/CHECK || { echo "build check failed"; exit 1; }' % (W, W),
     "one() {",
     "  cd %s/$1 || return" % T,
     '  [ "$(cat rc 2>/dev/null)" = 0 ] && return',
     "  m=$(tr ' ' '\\n' < args.txt | sed -n 's/^NAT_density_transform=//p')",
     "  f=$(tr ' ' '\\n' < args.txt | sed -n 's/^NAT_density_file=//p')",
     '  if [ -n "$m" ] && { [ "$(cat $(dirname $m)/rc 2>/dev/null)" != 0 ] || [ ! -s "$m" ]; }; then echo "$1: transform matrix missing or writer failed: $m"; return 1; fi',
     '  if [ -n "$f" ] && [ ! -s "$f" ]; then echo "$1: density missing: $f"; return 1; fi',
     '  echo "start $(date -u +%FT%TZ) $(hostname) job $SLURM_JOB_ID" > run.info',
     "  /usr/bin/time -v -o time.txt $B $(cat args.txt) > out.txt 2>&1; echo $? > rc",
     '  echo "end $(date -u +%FT%TZ)" >> run.info',
     "}",
     "export -f one; export B",
     "printf '%s\\n' " + " ".join(writers) + " | xargs -P 4 -I{} bash -c 'one {}'",
     "# readers start after all writers have ended (xargs returns only then)",
     "printf '%s\\n' " + " ".join(readers) + " | xargs -P 4 -I{} bash -c 'one {}'"]
open(T + "/all.sh", "w").write("\n".join(L) + "\n")
print(len(writers), "writers", len(readers), "readers")
