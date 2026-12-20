#!/usr/bin/env python3
"""check_c.py <C.mat> <OBDM.dat> <emax of the matrix> [hw=16]
Reads the armadillo binary matrix C (HO -> natural orbitals) and the density gamma (orbit-index file),
forms rho = C gamma C^T (and with C^T: C^T gamma C) in the HO basis and prints trace and <r^2> sums
for protons and neutrons (r^2 = sum_i r_i^2, as R2_p1/R2_n1; trace weighted with 2j+1).
b^2 = HBARC^2/M_NUCLEON/hw with the constants of src/PhysicalConstants.hh."""
import sys, numpy as np
HBARC = 197.3269718; MP = 938.2720813; MN = 939.5654133; MNUC = (MP + MN) / 2

def read_arma(fn):
    with open(fn, "rb") as f:
        assert f.readline().strip() == b"ARMA_MAT_BIN_FN008"
        r, c = map(int, f.readline().split())
        return np.fromfile(f, dtype="<f8", count=r * c).reshape((c, r)).T  # column major

def orbits(emax):
    """order of ModelSpace: N ascending; within N l descending, j2 descending (l+1/2 first), tz2 = -1 (p) then +1 (n)."""
    o = []
    for N in range(emax + 1):
        for l in range(N, -1, -2):
            n = (N - l) // 2
            for j2 in sorted({2 * l - 1, 2 * l + 1} - {-1}, reverse=True):
                for tz2 in (-1, 1): o.append((n, l, j2, tz2))
    return o

def main():
    cf, df, emax = sys.argv[1], sys.argv[2], int(sys.argv[3])
    hw = float(sys.argv[4]) if len(sys.argv) > 4 else 16.0
    b2 = HBARC ** 2 / MNUC / hw
    C = read_arma(cf); orb = orbits(emax); d = len(orb)
    assert C.shape == (d, d), (C.shape, d)
    g = np.zeros((d, d))
    for line in open(df):
        if line.startswith("#") or not line.strip(): continue
        t = line.split(); i, j, l, j2, tz2, ni, nj = map(int, t[:7])
        assert orb[i] == (ni, l, j2, tz2) and orb[j] == (nj, l, j2, tz2), ("orbit order mismatch", line)
        g[i, j] = g[j, i] = float(t[7])
    R = np.zeros((d, d))
    for a, (na, la, ja, ta) in enumerate(orb):
        R[a, a] = (2 * na + la + 1.5) * b2
        for b, (nb, lb, jb, tb) in enumerate(orb):
            if (lb, jb, tb) == (la, ja, ta) and nb == na + 1:
                R[a, b] = R[b, a] = -np.sqrt((na + 1) * (na + la + 1.5)) * b2
    w = np.array([o[2] + 1 for o in orb], float)
    for name, M in (("C", C), ("C^T", C.T)):
        rho = M @ g @ M.T
        print("variant rho = %s gamma %s^T:" % (name, name))
        for lab, tz in (("p", -1), ("n", 1)):
            m = np.array([o[3] == tz for o in orb])
            tr = sum(w[a] * rho[a, a] for a in range(d) if m[a])
            r2 = sum(w[a] * (R[a] @ rho[:, a]) for a in range(d) if m[a])  # sum_a (2j+1) (R rho)_aa
            print("  %s: trace = %.9f  <r^2>sum = %.9f fm^2" % (lab, tr, r2))
main()
