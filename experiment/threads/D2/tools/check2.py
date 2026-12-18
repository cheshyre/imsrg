#!/usr/bin/env python3
"""D2 check 2: pair storage (s-) / projection (j-) / native (n-) runs of a set, print CSV.
Usage: check2.py <set dir> [<set dir> ...]
Pairs: s-X with j-X, n-X with j-X, also with a one-token set prefix (f-s-X with f-j-X).
Convergence: rc==0 and no 'WARNING: IMSRG flow is not converged' line in out.txt.
Flow lines: i s E0 ||H|| err Om1 Om2 Om3 Eta1 Eta2 Eta3 Ncomm ...
"""
import os, re, sys, hashlib

IGN = {"threebody_projection", "scratch", "intfile", "flowfile"}
NAME = re.compile(r"^(?:([fg])-)?(s|j|n)-(.+)$")

def rd(d, f):
    p = os.path.join(d, f)
    return open(p, errors="replace").read() if os.path.isfile(p) else None

def args(d):
    t = rd(d, "args.txt")
    if t is None:
        return None
    a = {}
    for tok in t.split():
        k, _, v = tok.partition("=")
        a[k] = v
    return a

def load(d):
    if not os.path.isdir(d):
        return None
    r = {"dir": d, "rc": (rd(d, "rc") or "").strip()}
    out, tm = rd(d, "out.txt") or "", rd(d, "time.txt") or ""
    rows = []
    for line in out.splitlines():
        t = line.split()
        if len(t) >= 12 and t[0].isdigit():
            try:
                f = [float(x) for x in t[1:11]]
            except ValueError:
                continue
            rows.append((int(t[0]), t[2], f))
    r["steps"] = rows[-1][0] if rows else None
    r["E"] = rows[-1][1] if rows else None
    r["eta3"] = max((x[2][9] for x in rows), default=None)
    r["om3"] = max((x[2][6] for x in rows), default=None)
    rp = re.findall(r"Rp2_IMSRG: (-?[\d.]+)", out)
    r["rp2"] = rp[-1] if rp else None
    r["conv"] = ("" if not rows else ("no" if ("not converged" in out or r["rc"] != "0") else "yes"))
    k3 = re.findall(r"number of 3-body states kept:\s+(\d+) out of (\d+)", out)
    r["kept"] = k3[-1][0] if k3 else None
    st = re.findall(r"THREEBODY_STORAGE .*?elements=(\d+)", out)
    r["elem"] = st[-1] if st else None
    rss = re.findall(r"Maximum resident set size \(kbytes\): (\d+)", tm)
    r["rss"] = rss[0] if rss else None
    kp = os.path.join(d, "kept.txt")
    r["md5"] = hashlib.md5(open(kp, "rb").read()).hexdigest() if os.path.isfile(kp) else None
    r["args"] = args(d)
    r["ok"] = r["rc"] == "0" and r["E"] is not None and r["rp2"] is not None
    return r

def fmt(x):
    return "" if x is None else str(x)

def main(sets):
    cols = "set,pair,E_s,E_j,dE,Rp2_s,Rp2_j,dRp2,steps_s,steps_j,conv_s,conv_j,max_eta3,max_omega3,elements_s,elements_j,rss_s,rss_j,same_list,same_args,class,kept_s,kept_j"
    print(cols)
    for sd in sets:
        sd = sd.rstrip("/")
        sname = os.path.basename(sd)
        names = sorted(os.listdir(sd)) if os.path.isdir(sd) else []
        groups = {}
        for n in names:
            m = NAME.match(n)
            if m and os.path.isdir(os.path.join(sd, n)):
                groups.setdefault((m.group(1) or "", m.group(3)), {})[m.group(2)] = n
        for (pre, x), g in sorted(groups.items()):
            for kind in ("s", "n"):
                if kind not in g:
                    continue
                pair = (pre + "-" if pre else "") + kind + "-" + x
                s = load(os.path.join(sd, g[kind]))
                j = load(os.path.join(sd, g["j"])) if "j" in g else None
                row = {c: "" for c in cols.split(",")}
                row.update(set=sname, pair=pair + "~j")
                if s and j:
                    for tag, r in (("s", s), ("j", j)):
                        row["E_" + tag] = fmt(r["E"]); row["Rp2_" + tag] = fmt(r["rp2"])
                        row["steps_" + tag] = fmt(r["steps"]); row["conv_" + tag] = r["conv"]
                        row["elements_" + tag] = fmt(r["elem"]); row["rss_" + tag] = fmt(r["rss"])
                    row["kept_s"], row["kept_j"] = fmt(s["kept"]), fmt(j["kept"])
                    if s["md5"] and j["md5"]:
                        row["same_list"] = "yes" if s["md5"] == j["md5"] else "no"
                    if s["args"] is not None and j["args"] is not None:
                        ds = {k for k in set(s["args"]) | set(j["args"]) if s["args"].get(k) != j["args"].get(k)}
                        row["same_args"] = "yes" if ds <= IGN else "no"
                    e3 = [r["eta3"] for r in (s, j) if r["eta3"] is not None]
                    o3 = [r["om3"] for r in (s, j) if r["om3"] is not None]
                    if e3: row["max_eta3"] = "%.9f" % max(e3)
                    if o3: row["max_omega3"] = "%.9f" % max(o3)
                if not (s and j and s["ok"] and j["ok"]):
                    row["class"] = "MISSING"
                else:
                    dE = float(s["E"]) - float(j["E"]); dR = float(s["rp2"]) - float(j["rp2"])
                    row["dE"] = "%.9f" % dE; row["dRp2"] = "%.6f" % dR
                    if max(e3) == 0:
                        row["class"] = "TRIVIAL"
                    else:
                        row["class"] = "PASS" if (abs(dE) <= 1e-8 and abs(dR) <= 1.5e-6) else "FAIL"
                print(",".join(row[c] for c in cols.split(",")))

if __name__ == "__main__":
    main(sys.argv[1:])
