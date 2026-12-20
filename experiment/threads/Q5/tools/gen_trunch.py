#!/usr/bin/env python3
"""Set trunch: the test of set trunc for NNLOsat (16O, 40Ca, e_big 14).
2 writers (matrix of the B2 basis), 2 density runs B2 14 -> 10, 18 readers (B4, B5h, B5f; tb8 at e_small 6, tb10 at 6 and 8).
Submits nothing; never touches a directory that has rc."""
import os
W = "/pscratch/sd/h/heinzm/nat-study"
T = W + "/runs/Q5/trunch"; P = W + "/products/Q1/densities"; CB = W + "/builds/43f9269/libsci-zen3/imsrg++"
NL = {"O16": "o16", "Ca40": "ca40"}
def sub(args, new, drop=()):
    out, seen = [], set()
    for w in args.split():
        k = w.split("=")[0]
        if k in drop: continue
        out.append(f"{k}={new[k]}" if k in new else w); seen.add(k)
    return " ".join(out + [f"{k}={v}" for k, v in new.items() if k not in seen])
def wr(i, a):
    d = T + "/" + i
    if os.path.exists(d + "/rc"): return
    os.makedirs(d, exist_ok=True); open(d + "/args.txt", "w").write(a + "\n")
def names(i): return {"intfile": i, "flowfile": i + ".flow"}
wid = {n: f"w_nnlosat_{NL[n]}_B2_eb14" for n in NL}
did = {n: f"d_nnlosat_{NL[n]}_B2_eb14_ed10" for n in NL}
for n in NL:
    src = open(f"{P}/{n}_NNLOsat_B2_ebig14_edens8/input.txt").read().split("\n")[1]
    wr(wid[n], sub(src, {"emax_imsrg": 4, "write_omega": "true", **names(wid[n])}, drop=("compute_obdm",)))
    wr(did[n], sub(src, {"emax_imsrg": 10, **names(did[n])}))
tb8, tb10 = [], {n: [] for n in NL}
for tb, es in ((8, 6), (10, 8), (10, 6)):
    for n in NL:
        for b in ("B4", "B5h", "B5f"):
            i = f"nnlosat_{NL[n]}_{b}_eb14_tb{tb}_es{es}"
            dens = f"{P}/{n}_NNLOsat_B2_ebig14_edens8/{n}_NNLOsat_B2_ebig14_edens8_Rank0_OBDM.dat" if tb == 8 else f"{T}/{did[n]}/{did[n]}_Rank0_OBDM.dat"
            a = open(f"{W}/runs/Q4/b45/nnlosat_{NL[n]}_{b}_d10_eb14_es{es}/args.txt").read()
            wr(i, sub(a, {"NAT_density_file": dens, "NAT_density_basis": "transform",
                          "NAT_density_transform": f"{T}/{wid[n]}/{wid[n]}_Rank0C.mat", "NAT_density_emax": 14, **names(i)}))
            (tb8 if tb == 8 else tb10[n]).append(i)
# the 40Ca density is the longest run: start it and the 16O one first, the writers next to them
order = [did["Ca40"], did["O16"], wid["O16"], wid["Ca40"]] + tb8 + tb10["O16"] + tb10["Ca40"]
s = f"""#!/bin/bash
# set trunch: 2 densities, 2 writers, 18 readers; 4 at a time with 32 threads, build 43f9269 (tools/gen_trunch.py)
export OMP_NUM_THREADS=32 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false OMP_STACKSIZE=1G
export T={T} B={CB}
grep -q "EHF = -104.7160805" {W}/builds/43f9269/CHECK && grep -q "Core Energy = -142.649636" {W}/builds/43f9269/CHECK || {{ echo "build check failed"; exit 1; }}
rm -f $T/*/rc_failed
one() {{
  cd $T/$1 || return 0
  [ "$(cat rc 2>/dev/null)" = 0 ] && return 0
  # wait for the runs of this set that this one reads; a failed one leaves rc != 0 from this job
  for k in NAT_density_transform NAT_density_file; do
    f=$(tr ' ' '\\n' < args.txt | sed -n "s/^$k=//p"); [ -n "$f" ] || continue
    case $f in $T/*) until [ "$(cat $(dirname $f)/done_$SLURM_JOB_ID 2>/dev/null)" ] || [ "$(cat $(dirname $f)/rc 2>/dev/null)" = 0 ]; do sleep 20; done
      [ "$(cat $(dirname $f)/rc 2>/dev/null)" = 0 ] || {{ echo "$1: input run failed: $f"; return 0; }};; esac
    [ -s "$f" ] || {{ echo "$1: input missing: $f"; return 0; }}
  done
  echo "start $(date -u +%FT%TZ) $(hostname) job $SLURM_JOB_ID" > run.info
  /usr/bin/time -v -o time.txt $B $(cat args.txt) > out.txt 2>&1; echo $? > rc; cat rc > done_$SLURM_JOB_ID
  echo "end $(date -u +%FT%TZ)" >> run.info
}}
export -f one
printf '%s\\n' {" ".join(order)} | xargs -P 4 -I{{}} bash -c 'one {{}}'
"""
s = s.replace("rm -f $T/*/rc_failed\n", "")
open(T + "/all.sh", "w").write(s); print(len(order), "runs")
