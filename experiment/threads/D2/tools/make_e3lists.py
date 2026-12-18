#!/usr/bin/env python3
"""Write triple lists for check 2 (e3proj) and verify the index order against code-written kept lists."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count3b import orbits

D = "/pscratch/sd/h/heinzm/nat-study/threads/D2/lead/experiment/threads/D2/data/lists"
R = "/pscratch/sd/h/heinzm/nat-study/runs/D2/chk2"

def write(name, emax, emax_each, esum):
    orbs = orbits(emax); n = len(orbs); cnt = 0
    with open(os.path.join(D, name), "w") as f:
        f.write("# p q r (orbit indices of the IMSRG model space, p<=q<=r); every e<=%d, e_p+e_q+e_r<=%d, emax=%d\n" % (emax_each, esum, emax))
        for p in range(n):
            for q in range(p, n):
                for r in range(q, n):
                    es = [orbs[i]["e"] for i in (p, q, r)]
                    if max(es) <= emax_each and sum(es) <= esum:
                        f.write("%d %d %d\n" % (p, q, r)); cnt += 1
    print(name, cnt)

def check(path, emax, eps=2.0, eF=1.5):
    orbs = orbits(emax); viol = []; n = 0
    for ln in open(path):
        if ln.startswith("#") or not ln.strip():
            continue
        t = tuple(int(x) for x in ln.split()[:3]); n += 1
        if sum(abs(orbs[i]["e"] - eF) for i in t) > eps:
            viol.append(t)
    print(path, "triples", n, "violations", len(viol), viol[:3])
    return len(viol)

if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    write("e3_E6.txt", 3, 3, 6)
    write("e3_b2.txt", 3, 2, 6)
    write("e4_b2.txt", 4, 2, 6)
    v = check(R + "/s-e3-dE2/kept.txt", 3) + check(R + "/s-e4-e3b2-dE2/kept.txt", 4)
    print("total violations", v)
