#!/usr/bin/env python3
"""D2 check 5: measured THREEBODY_STORAGE (last line of out.txt) vs independent count3b.
Usage: check5.py <run_dir> [<run_dir> ...]   Prints CSV rows.
Defaults when absent from args.txt: emax_3body_imsrg=emax, e3max_imsrg=min(12,3*emax) (Parameters.hh:168-169).
Kept list: <run>/<threebody_cut_write> if set and present; else threebody_cut_file if threebody_cut=file; else none.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import count3b

def read_args(d):
    a = {}
    for tok in open(os.path.join(d, "args.txt")).read().split():
        if "=" in tok:
            k, v = tok.split("=", 1); a[k] = v
    return a

def check(d):
    a = read_args(d)
    emax = int(a["emax"])
    e3b = int(a.get("emax_3body_imsrg", -1)); e3b = emax if e3b < 0 else e3b
    e3m = int(a.get("e3max_imsrg", -1)); e3m = min(12, 3 * emax) if e3m < 0 else e3m
    last = None
    for line in open(os.path.join(d, "out.txt"), errors="replace"):
        if "THREEBODY_STORAGE" in line:
            last = line
    m = re.search(r"kets=(\d+) elements=(\d+) bytes=(\d+)", last or "")
    if not m:
        return None
    K, E, B = map(int, m.groups())
    tin = None
    w = a.get("threebody_cut_write", "")
    if w and os.path.exists(os.path.join(d, w)):
        tin = os.path.join(d, w)
    elif a.get("threebody_cut") == "file" and a.get("threebody_cut_file"):
        tin = a["threebody_cut_file"]
    cut, _, _ = count3b.count(emax, e3b, e3m, triples_in=tin)
    _, ck, ce, cb = cut
    ok = "yes" if (ck, ce, cb) == (K, E, B) else "no"
    return [os.path.basename(d.rstrip("/")), K, E, B, ck, ce, cb, ok, d]

if __name__ == "__main__":
    print("run,K,E,B,count_kets,count_elements,count_bytes,match,dir")
    for d in sys.argv[1:]:
        r = check(d)
        print(",".join(map(str, r)) if r else "%s,NO_STORAGE_LINE,,,,,,no,%s" % (os.path.basename(d.rstrip('/')), d))
