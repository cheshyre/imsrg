#!/usr/bin/env python3
"""Cycle 21 card C: splitting test of the (6,12) gain (q3-spl2-n7) and cut at equal storage (q3-cut3-l). Standard library only."""
import os, re, csv
R = "/pscratch/sd/h/heinzm/nat-study/runs/Q3"
T = "/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3"
D = T + "/data/"
def rc0(d):
    p = os.path.join(d, "rc")
    return os.path.exists(p) and open(p).read().strip() == "0"
def core(d):
    if not rc0(d): return None
    e = None
    for l in open(os.path.join(d, "out.txt"), errors="replace"):
        m = re.match(r"\s*Core Energy\s*=\s*(\S+)", l)
        if m: e = float(m.group(1))
    return e
def fmt(x): return "" if x is None else round(x, 6)
def sub(a, b): return None if a is None or b is None else a - b
# ---- splitting
rows = []; step = {}
for b in ("B2x8", "B5x8"):
    for scheme in ("default (0.25)", "no splitting (wns-)"):
        if scheme.startswith("default"):
            i2 = R + "/q3-l3p-s/tri-O16-%s-e6" % b
            n412 = R + "/q3-l3p2-m/n7-O16-%s-e6-t4-E12" % b
            n69 = R + "/q3-l3p2-l/n7-O16-%s-e6-t6-E9" % b
        else:
            i2 = R + "/q3-spl-i2/wns-i2-O16-%s-e6" % b
            n412 = R + "/q3-spl2-n7/wns-n7-O16-%s-e6-t4-E12" % b
            n69 = R + "/q3-spl2-n7/wns-n7-O16-%s-e6-t6-E9" % b
        e2 = core(i2); a = core(n412); c = core(n69)
        d1 = sub(a, e2); d2 = sub(c, e2); st = sub(d2, d1)
        step[(b, scheme)] = st
        rows.append(dict(basis=b, scheme=scheme, E_IMSRG2=fmt(e2), E_N7_4_12=fmt(a), E_N7_6_9=fmt(c), dE_N7_4_12=fmt(d1), dE_N7_6_9=fmt(d2),
                         step_4_12_to_6_9=fmt(st), run_dirs=" ; ".join([i2, n412, n69])))
sch = ("default (0.25)", "no splitting (wns-)")
diff = {s: sub(step[("B5x8", s)], step[("B2x8", s)]) for s in sch}
chg = sub(diff[sch[1]], diff[sch[0]])
for s in sch:
    rows.append(dict(basis="B5x8 - B2x8", scheme=s, step_4_12_to_6_9=fmt(diff[s]), run_dirs="derived from the rows above"))
rows.append(dict(basis="change of (B5-B2) no-split minus default", scheme="", step_4_12_to_6_9=fmt(chg), run_dirs="derived"))
fn = ["basis", "scheme", "E_IMSRG2", "E_N7_4_12", "E_N7_6_9", "dE_N7_4_12", "dE_N7_6_9", "step_4_12_to_6_9", "run_dirs"]
with open(D + "splitting_cycle21.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fn); w.writeheader(); w.writerows(rows)
for r in rows: print({k: r.get(k, "") for k in fn[:-1]})
print("change of B5-B2 step between schemes:", chg)
print("RULE cycle 15:", "(6,12) gain NOT SEPARABLE from the scheme" if chg is not None and abs(chg) > 0.01 else "separable (change <= 0.01)")
bch = 0
for dd in sorted(os.listdir(R + "/q3-spl2-n7")):
    p = R + "/q3-spl2-n7/" + dd + "/out.txt"
    if os.path.exists(p):
        n = sum(1 for l in open(p, errors="replace") if "BCH_Transform not converged" in l)
        print("BCH not converged", dd, n)
# ---- cut
err = {}; unc = {}
for r in csv.DictReader(open(D + "cut_error_cycle17.csv")):
    if r["space"] == "(6,12)":
        err[(r["basis"], int(r["elements"]))] = float(r["error"])
        unc[r["basis"]] = r["run_dir_uncut"] if "run_dir_uncut" in r else None
cut = []
tgts = {"cm1": 17530526, "cm2": 100530270}
for dd in sorted(os.listdir(R + "/q3-cut3-l")):
    d = R + "/q3-cut3-l/" + dd
    if not os.path.isdir(d): continue
    m = re.match(r"(cm\d)-n7-O16-(B\d)x10-e6-t6-E12", dd)
    tag, b = m.groups()
    if not rc0(d):
        print("rc != 0", d); continue
    txt = open(d + "/out.txt", errors="replace").read()
    st = int(re.findall(r"THREEBODY_STORAGE.*elements=(\d+)", txt)[-1])
    ud = R + "/q3-l3p5-m/n7-O16-%sx10-e6-t6-E12" % b
    ec, eu = core(d), core(ud)
    partner = {"B4": "B1", "B5": "B2"}[b]; tg = tgts[tag]
    pe = err[(partner, tg)]
    e = ec - eu
    cut.append(dict(basis=b, run=dd, elements_printed=st, target=tg, E_cut=ec, E_uncut=eu, error=round(e, 6), partner=partner,
                    partner_error_at_target=pe, ratio_error=round(e / pe, 3), run_dir=d, uncut_run_dir=ud))
with open(D + "cut_equal_cycle21.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(cut[0])); w.writeheader(); w.writerows(cut)
for r in cut: print(r)
for tag, tg in tgts.items():
    rs = [r for r in cut if r["target"] == tg]
    ok = all(r["ratio_error"] < 0.9 for r in rs)
    print("count", tg, "ratios", [(r["basis"], r["ratio_error"]) for r in rs], "smaller by >10%:", ok)
allok = all(r["ratio_error"] < 0.9 for r in cut)
print("RULE cycle 17 (both counts, per basis pair):", "density basis better at equal storage" if allok and len(cut) == 4 else "no consistent advantage")
