#!/usr/bin/env python3
"""Generate Q5 set compca (Ca40, hw 16, e_big 14): 2 writers, 2 checks, 24 composite runs, all.sh.
Submits nothing; never touches a dir with rc."""
import os
W = "/pscratch/sd/h/heinzm/nat-study"
P = W + "/products/Q1/densities"
CB = W + "/builds/43f9269/libsci-zen3/imsrg++"
TO = W + "/runs/Q5/comp"
T = W + "/runs/Q5/compca"
D = T + "/dens"
TOOL = "/pscratch/sd/h/heinzm/nat-study/threads/Q5/lead/experiment/threads/Q5/tools/compose.py"
PY = "$PY"  # set at the top of all.sh: cray python 3.11.7, else /usr/bin/python3 (line added to all.sh by the lead)
INTS = ["em1820", "nnlosat"]
IN = {"em1820": "EM1820", "nnlosat": "NNLOsat"}
DROP = ("NAT_density_file", "NAT_density_basis", "NAT_density_transform", "NAT_density_emax")
VAR = {"C4": "B4", "C5": "B5h", "C5f": "B5f"}

def rd(p): return open(p).read().strip()
def locked(d): return os.path.exists(d + "/rc")
def wr(i, s):
    d = T + "/" + i
    if locked(d): return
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
def q4(n, v, es):
    """Q4 b45 argument line; es 10 = es 8 line with emax_imsrg=10."""
    s = rd("%s/runs/Q4/b45/%s_ca40_%s_d10_eb14_es%d/args.txt" % (W, n, v, 8 if es == 10 else es))
    return sub(s, {"emax_imsrg": "emax_imsrg=10"}) if es == 10 else s

def wdir(n): return "w_%s_MP2_eb14" % n
def wmat(n): return "%s/%s/%s_Rank0_C_HO2HF.mat" % (T, wdir(n), wdir(n))
def wmp2(n): return "%s/%s/%s_Rank0_MP2_OBDM.dat" % (T, wdir(n), wdir(n))
def zd(n): return "%s/zd_%s.dat" % (D, n)
def comp(n, ed): return "%s/comp_%s_ed%d.dat" % (D, n, ed)
def small_mp2(n, ed):
    if ed == 8: base = "%s/runs/Q1/mp2e8/Ca40_%s_MP2_e8/Ca40_%s_MP2_e8" % (W, IN[n], IN[n])
    else:
        sd = "mp2e10" if n == "em1820" else "mp2e10h"
        base = "%s/runs/Q1/%s/Ca40_%s_MP2_e10/Ca40_%s_MP2_e10" % (W, sd, IN[n], IN[n])
    return base + "_Rank0_MP2_OBDM.dat", base + "_Rank0_C_HO2HF.mat"
def imsrg(n, ed): return "%s/Ca40_%s_B0_ebig%d_edens%d/Ca40_%s_B0_ebig%d_edens%d_Rank0_OBDM.dat" % (P, IN[n], ed, ed, IN[n], ed, ed)

def reader(i, base, dens, n):
    wr(i, sub(base, {"NAT_density_file": "NAT_density_file=" + dens, "NAT_density_basis": "NAT_density_basis=transform",
                     "NAT_density_transform": "NAT_density_transform=" + wmat(n), "NAT_density_emax": "NAT_density_emax=14",
                     "intfile": "intfile=" + i, "flowfile": "flowfile=%s.flow" % i}))

os.makedirs(D, exist_ok=True)
writers, checks, comps, composes = [], [], [], []
for n in INTS:
    i = wdir(n); writers.append(i)
    wr(i, sub(q4(n, "B4", 8), {"emax_imsrg": "emax_imsrg=4", "NAT_write_density": "NAT_write_density=true",
                              "intfile": "intfile=" + i, "flowfile": "flowfile=%s.flow" % i}, drop=DROP))
    i = "%s_ca40_chk_eb14_es6" % n; checks.append(i); reader(i, q4(n, "B4", 6), zd(n), n)
    sm = small_mp2(n, 8)
    composes.append("%s %s --big-dens %s --big-C %s --big-emax 14 --small-C %s --small-emax 8 --small-mp2 %s --out %s --zero-delta"
                    % (PY, TOOL, wmp2(n), wmat(n), sm[1], sm[0], zd(n)))
    for ed in (8, 10):
        sm = small_mp2(n, ed)
        composes.append("%s %s --big-dens %s --big-C %s --big-emax 14 --small-C %s --small-emax %d --small-mp2 %s --small-imsrg %s --out %s"
                        % (PY, TOOL, wmp2(n), wmat(n), sm[1], ed, sm[0], imsrg(n, ed), comp(n, ed)))
for es in (8, 6):
    for n in ("nnlosat", "em1820"):
        for c, v in VAR.items():
            for ed in (8, 10):
                i = "%s_ca40_%s_eb14_ed%d_es%d" % (n, c, ed, es); comps.append(i)
                reader(i, q4(n, v, es), comp(n, ed), n)

gate = ('g() { cd %s/$1 2>/dev/null && grep "Core Energy" out.txt | tail -1 | awk \'{print $NF}\'; }\n' % T +
        'c1=$(g em1820_ca40_chk_eb14_es6); c2=$(g nnlosat_ca40_chk_eb14_es6)\n'
        'k1=$(grep "Core Energy" %s/runs/Q4/h1nat/em1820_ca40_B1_eb14_es6/out.txt | tail -1 | awk \'{print $NF}\')\n' % W +
        'k2=$(grep "Core Energy" %s/runs/Q4/ca40h/nnlosat_ca40_B1_eb14_es6/out.txt | tail -1 | awk \'{print $NF}\')\n' % W +
        'ok=$(awk -v a="$c1" -v b="$k1" -v c="$c2" -v d="$k2" \'BEGIN{ if (a==""||c=="") {print 0; exit} x=a-b; if(x<0)x=-x; y=c-d; if(y<0)y=-y; print (x<=5e-6 && y<=5e-6)?1:0 }\')\n'
        '[ "$ok" = 1 ] || { echo "em1820 chk=$c1 known=$k1; nnlosat chk=$c2 known=$k2" > %s/GATE_FAILED; exit 1; }' % T)
L = ["#!/bin/bash",
     "# set compca: 2 writers; compose; 2 checks; gate; 24 composite runs (tools/gen_compca.py). 4 at a time, 32 threads, build 43f9269",
     'TO=%s; r=""; [ -e $TO/GATE_FAILED ] && r="$r comp/GATE_FAILED_exists"; for k in em1820 nnlosat; do [ "$(cat $TO/${k}_o16_chk_eb14_es6/rc 2>/dev/null)" = 0 ] || r="$r ${k}_o16_chk_eb14_es6_rc_not_0"; done; [ -z "$r" ] || { echo "comp gate not passed:$r" > %s/GATE_FAILED; exit 1; }' % (TO, T),
     "PY=/opt/cray/pe/python/3.11.7/bin/python3; $PY -c \"import numpy\" 2>/dev/null || PY=/usr/bin/python3",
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
     "mkdir -p %s" % D] + composes + [
     'ls %s/zd_*.dat %s/comp_*.dat | wc -l | grep -q "^6$" || { echo "compose failed" > %s/GATE_FAILED; exit 1; }' % (D, D, T),
     "printf '%s\\n' " + " ".join(checks) + " | xargs -P 4 -I{} bash -c 'one {}'",
     gate,
     "printf '%s\\n' " + " ".join(comps) + " | xargs -P 4 -I{} bash -c 'one {}'"]
open(T + "/all.sh", "w").write("\n".join(L) + "\n")
print(len(writers), "writers", len(checks), "checks", len(comps), "composite runs")
