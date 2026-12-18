"""Cycle 9: run sets for the gap 2026-12-19 08:00 to 12-20 10:00 UTC, derived from lines of earlier sets. Submit with OMP_STACKSIZE=1G."""
import os, re
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "runsets")
L = {}
for s in ("intnat", "intb0", "b3h2", "h1nat", "h4", "ref12", "hwhard", "same8", "hard10"):
    for l in open(os.path.join(D, s + ".txt")):
        if l.strip() and l[0] != "#":
            k, a = l.strip().split(" ", 1); L[k] = a
def setk(a, **kw):
    for k, v in kw.items():
        a, n = re.subn(r"(^| )%s=\S+" % k, r"\g<1>%s=%s" % (k, v), a); assert n == 1, (k, a)
    return a
def nat(i, n, b, eb, es):
    """NAT run from the line of the same interaction (with hw), nucleus and basis."""
    src = next(k for k in L if re.match(r"%s_%s_%s_eb\d+_es\d+$" % (i, n, b), k))
    return ("%s_%s_%s_eb%d_es%d" % (i, n, b, eb, es), setk(L[src], emax=eb, emax_imsrg=es))
def hf(i, n, e):
    """HF run: a B1 line of the same case without the natural-orbital arguments."""
    a = re.sub(r" emax_imsrg=\S+", "", nat(i, n, "B1", e, e)[1])
    return ("%s_%s_B0_e%d" % (i, n, e), setk(a, basis="HF"))
def write(name, note, rows):
    assert len(dict(rows)) == len(rows)
    with open(os.path.join(D, name + ".txt"), "w") as f:
        f.write("# Q4 run set %s (cycle 9): %s; submit with OMP_STACKSIZE=1G\n" % (name, note))
        for k, a in rows: f.write(k + " " + a + "\n")
H, B = ("nnlosat", "dn2lo394"), ("B1", "B2", "B3")
HW = ("nnlosathw12", "nnlosathw14", "dn2lo394hw12", "dn2lo394hw20")
write("hwhardr", "16O HF e6 to e12 at the other frequencies, hard interactions", [hf(i, "o16", e) for e in (12, 10, 8, 6) for i in HW])
write("hwhard10", "16O B1/B2/B3 es10 at the other frequencies, hard interactions", [nat(i, "o16", b, 14, 10) for i in HW for b in B])
write("ca40hr", "40Ca HF e6 to e12, hard interactions", [hf(i, "ca40", e) for e in (12, 10, 8, 6) for i in H])
k, a = nat("nnlosat", "ca40", "B2", 14, 6)
write("ca40h", "40Ca B1/B2/B3 eb14 es6/8/10, hard interactions, and B2 mp2 ordering for NNLOsat",
      [nat(i, "ca40", b, 14, es) for i in H for es in (10, 8, 6) for b in B]
      + [(nat("nnlosat", "ca40", "B2", 14, es)[0] + "_ordmp2", nat("nnlosat", "ca40", "B2", 14, es)[1] + " NAT_order=mp2") for es in (6, 8)])
write("hard12", "eb14 es12 for the hard interactions (16O, 40Ca) and B3 EM1.8/2.0; 48Ca B1/B3 12 -> 12",
      [nat(i, n, b, 14, 12) for n in ("o16", "ca40") for i in H for b in B]
      + [nat("em1820", n, "B3", 14, 12) for n in ("o16", "ca40")] + [nat("em1820", "ca48", b, 12, 12) for b in ("B1", "B3")])
write("eb16h", "16O e_big 16, es 8/10, hard interactions", [nat(i, "o16", b, 16, es) for i in H for b in B for es in (8, 10)])
write("ca48b3", "48Ca B3 in the H4 grid: eb16 es8/10/12, eb14 es12",
      [nat("em1820", "ca48", "B3", 16, es) for es in (12, 10, 8)] + [nat("em1820", "ca48", "B3", 14, 12)])
write("ca40hr14", "40Ca HF e14, hard interactions", [hf(i, "ca40", 14) for i in H])
