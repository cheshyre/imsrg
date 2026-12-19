"""Cycle 12: run set b45 (charter level 2). IMSRG(2) densities of Q1 (HF basis, e_dens 10) read at e_big 14, es 6/8.
B4 = pure, B5h = hybrid (as B2), B5f = frozen (as B3). B1d/B2d/B3d = same with the MP2 density at e_dens 10 (control:
separates density type from e_dens). Submit with OMP_STACKSIZE=1G, build 43f9269."""
import csv, os, re
H = os.path.dirname(os.path.abspath(__file__)); D = H + "/../runsets/"
P = {}
for r in csv.DictReader(open("/pscratch/sd/h/heinzm/nat-study/products/D1/transform_pairs.csv")):
    assert r["verdict"] == "ok"; P[os.path.basename(os.path.dirname(r["density"]))] = (r["density"], r["matrix"])
L = {}
for s in ("intnat", "h1nat", "h4", "ca40h"):
    for l in open(D + s + ".txt"):
        if l.strip() and l[0] != "#": k, a = l.strip().split(" ", 1); L[k] = a
K = {"nnlosat": "NNLOsat", "dn2lo394": "DN2LOGO394", "em1820": "EM1820"}; N = {"o16": "O16", "ca40": "Ca40", "ca48": "Ca48"}
FL = {"1": "", "2": " use_HF_reference_in_NAT=true", "3": " NAT_frozen=true"}
def run(i, n, b, es, mp2):
    dens, mat = P["%s_%s_B0_ebig10_edens10" % (N[n], K[i])]
    if mp2: dens = mat.replace("_C_HO2HF.mat", "_MP2_OBDM.dat")
    assert os.path.getsize(dens) and os.path.getsize(mat)
    a = L["%s_%s_B1_eb14_es%d" % (i, n, es)]
    a = re.sub(r" (intfile|flowfile)=\S+", "", a)
    assert "use_HF" not in a and "NAT_" not in a and "emax=14 " in a and "emax_imsrg=%d" % es in a
    lab = {"1": "B1d", "2": "B2d", "3": "B3d"}[b] if mp2 else {"1": "B4", "2": "B5h", "3": "B5f"}[b]
    return "%s_%s_%s_d10_eb14_es%d" % (i, n, lab, es), a + FL[b] + " NAT_density_file=%s NAT_density_basis=transform NAT_density_transform=%s NAT_density_emax=10" % (dens, mat)
C = [("nnlosat", "o16"), ("nnlosat", "ca40"), ("em1820", "o16"), ("em1820", "ca40"), ("dn2lo394", "o16"), ("em1820", "ca48")]
rows = []
for i, n in C:
    for mp2 in ((False, True) if i == "nnlosat" else (False,)):
        rows += [run(i, n, b, es, mp2) for es in (6, 8) for b in "123"]
assert len(dict(rows)) == len(rows) == 48
with open(D + "b45.txt", "w") as f:
    f.write("# Q4 run set b45 (cycle 12): B4/B5h/B5f from IMSRG(2) densities e_dens 10 at e_big 14, es 6/8, and MP2 controls B1d/B2d/B3d; OMP_STACKSIZE=1G, build 43f9269\n")
    for k, a in rows: f.write(k + " " + a + "\n")
