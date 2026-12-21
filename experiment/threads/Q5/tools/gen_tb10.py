#!/usr/bin/env python3
"""Set tb10: the reference points missing in trunch (T4, T5, T5f at e_small 10, NNLOsat 16O and 40Ca: truncation error inside one basis),
and the frozen form from the truncated-basis density for EM1.8/2.0 (T5f, 40Ca and 48Ca, e_small 8; partners trunc B5h, Q4/b45 B5f).
args are copied from the finished reader; only emax_imsrg, the form of the basis, and file names change. Submits nothing."""
import os
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q5"; T = R + "/tb10"
def sub(args, new, drop=()):
    out = []
    for w in args.split():
        k = w.split("=")[0]
        if k in drop: continue
        out.append(f"{k}={new[k]}" if k in new else w)
    return out
ids = []
def wr(i, src, new, drop=(), add=()):
    d = f"{T}/{i}"
    a = sub(open(src + "/args.txt").read(), {**new, "intfile": i, "flowfile": i + ".flow"}, drop) + list(add)
    for w in a:
        if w.startswith(("NAT_density_file=", "NAT_density_transform=")): assert os.path.getsize(w.split("=", 1)[1]) > 0, w
    ids.append(i)
    if os.path.exists(d + "/rc"): return
    os.makedirs(d, exist_ok=True); open(d + "/args.txt", "w").write(" ".join(a) + "\n")
for n in ("ca40", "o16"):
    for v in ("B4", "B5h", "B5f"):
        wr(f"nnlosat_{n}_{v}_eb14_tb10_es10", f"{R}/trunch/nnlosat_{n}_{v}_eb14_tb10_es8", {"emax_imsrg": 10})
for n in ("ca40", "ca48"):
    wr(f"em1820_{n}_B5f_eb14_tb10_es8", f"{R}/trunc/em1820_{n}_B5_eb14_tb10_es8", {}, ("use_HF_reference_in_NAT",), ("NAT_frozen=true",))
s = open(R + "/trunch/all.sh").read().replace("set trunch: 2 densities, 2 writers, 18 readers", "set tb10: 8 readers").replace("gen_trunch.py", "gen_tb10.py").replace("/runs/Q5/trunch", "/runs/Q5/tb10")
open(T + "/all.sh", "w").write(s[:s.index("printf '%s\\n'")] + "printf '%s\\n' " + " ".join(ids) + " | xargs -P 4 -I{} bash -c 'one {}'\n")
print(len(ids), "readers")
