"""Cycle 8: rerun sets for e_small >= 10 with OMP_STACKSIZE=1G, derived from the lines of the crashed sets."""
import os, re
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runsets")
L = {}
for s in ("intnat", "intb0", "intref14", "h1e12", "ref14ca", "b3h2", "h1nat", "h4", "ref12"):
    for l in open(os.path.join(D, s + ".txt")):
        if l.strip() and l[0] != "#":
            k, a = l.strip().split(" ", 1); L[k] = a
def setk(a, **kw):
    for k, v in kw.items():
        a, n = re.subn(r"(^| )%s=\S+" % k, r"\g<1>%s=%s" % (k, v), a); assert n == 1, (k, a)
    return a
def write(name, note, rows):
    assert len(dict(rows)) == len(rows)
    with open(os.path.join(D, name + ".txt"), "w") as f:
        f.write("# Q4 run set %s (cycle 8): %s; submit with OMP_STACKSIZE=1G\n" % (name, note))
        for k, a in rows: f.write(k + " " + a + "\n")
same = lambda *ks: [(k, L[k]) for k in ks]
hard = [(i + "_o16_%s_eb14_es10" % b) for i in ("nnlosat", "dn2lo394") for b in ("B1", "B2")]
b3 = [(i + "_o16_B3_eb14_es10", setk(L[i + "_o16_B3_eb14_es8"], emax_imsrg=10)) for i in ("nnlosat", "dn2lo394")]
chk = [(k + "_stk", L[k]) for k in ("em1820_o16_B2_eb14_es10", "em1820_ca40_B2_eb14_es10", "em1820_ca48_B2_eb14_es10")]
write("hard10", "es 10 for the hard interactions, B3 es 10, and three repeats (_stk) of finished B2 es 10 runs",
      same(*hard) + b3 + same(*["em1820_%s_B3_eb14_es10" % n for n in ("o16", "ca40", "ca48")]) + chk)
def twelve(n, b): return setk(L["em1820_%s_%s_eb14_es8" % (n, b)], emax=12, emax_imsrg=12)
write("same12", "B1/B2/B3 12 -> 12 for 16O and 40Ca, and 16O HF e12 for the hard interactions",
      [("em1820_%s_%s_eb12_es12" % (n, b), twelve(n, b)) for n in ("o16", "ca40") for b in ("B1", "B2", "B3")]
      + same("nnlosat_o16_B0_e12", "dn2lo394_o16_B0_e12"))
write("nat12", "eb14 es12 (16O B2 is in runs/D1/crashF)",
      same("em1820_o16_B1_eb14_es12", "em1820_ca40_B1_eb14_es12", "em1820_ca40_B2_eb14_es12")
      + [("em1820_ca48_B1_eb14_es12", setk(L["em1820_ca48_B1_eb14_es10"], emax_imsrg=12))])
write("ref14h", "16O HF emax 14 references, hard interactions", same("nnlosat_o16_B0_e14", "dn2lo394_o16_B0_e14"))
write("ref14c", "Ca HF emax 14 references", same("em1820_ca40_B0_e14", "em1820_ca48_B0_e14"))
