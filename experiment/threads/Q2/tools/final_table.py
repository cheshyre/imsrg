import csv, re
D = "experiment/threads/Q2/data/"
EXPECT = ["int","nuc","hw","ns","e_big","e_dens","X","quantity","B1","B4","B2","B5","B3","BF","B4/B1","B5/B2","BF/B3","B5/B1"]
rows, seen, dups, header_ok = {}, set(), [], False
for line in open(D + "ratios.md"):
    if not line.startswith("|"): continue
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if c[0] == "int":
        header_ok = (c == EXPECT); assert header_ok, c; continue
    if len(c) != 18 or c[0].startswith("-"): continue
    assert header_ok
    i, n, hw, ns, eb, ed, X, q = c[:8]
    m = re.fullmatch(r"T\((\d+)\)", q)
    if X != "E" or not m: continue
    key = (i, n, hw, ns, eb, ed, q)
    if key in seen: dups.append(key); continue
    seen.add(key)
    rows[key] = (c, int(m.group(1)))
def f(v, p): return "" if v == "" else f"{float(v):.{p}f}"
def q2(a, b): return "" if "" in (a, b) else f"{float(a)/float(b):.2f}"  # from T, not from the rounded ratio column
out = []
for (i, n, hw, ns, eb, ed, q), (c, es) in rows.items():
    sch = "split" if ns == "0" else "unsplit"
    out.append([i, n, hw, int(eb), int(ed), sch, es] + [f(v,1) for v in c[8:14]] + [q2(c[8+a],c[8+b]) for a,b in ((1,0),(3,2),(5,4))])
out.sort(key=lambda r: (r[0], r[1], r[3], r[5], r[6], r[2], r[4]))
H = ["interaction","nucleus","hw","e_big","e_dens","scheme","e_small","T(B1)","T(B4)","T(B2)","T(B5)","T(B3)","T(BF)","B4/B1","B5/B2","BF/B3"]
with open(D + "final_table.csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(H); w.writerows(out)
with open(D + "final_table.md", "w") as fh:
    fh.write("Final truncation-error table T(e) = E(B, e_big -> e) - E(B, e_big -> e_big), energies in keV, derived from data/ratios.md (X = E rows, T(6), T(8), T(10)). Ratios computed from T. Within a row the runs may come from different builds (e8c2cef, 1e46cfc, 43f9269, e0f6d48, baseline); the input settings are equal.\n\n")
    fh.write("| " + " | ".join(H) + " |\n|" + "---|"*len(H) + "\n")
    for r in out: fh.write("| " + " | ".join(str(x) for x in r) + " |\n")
print(len(out), "rows;", len(dups), "duplicates", dups)
