#!/usr/bin/env python3
"""compose.py: composite density rho = rho_MP2(big) + [rho_IMSRG2 - rho_MP2](small), added in the HO basis.
  compose.py --big-dens MP2_OBDM_big --big-C C_big.mat --big-emax 14 \
             --small-C C_small.mat --small-emax 8 --small-mp2 MP2_OBDM_small --small-imsrg IMSRG_OBDM_small \
             --out OUT.dat [--zero-delta]
C_HO2HF.mat conventions as in the task: rho_HF = C^T rho_HO C, so rho_HO = C rho_HF C^T.
Output: OBDM file in the big HF basis, full upper triangle in each (l, j2, tz2) block, 14 digits.
--zero-delta: big MP2 density after the full round trip HF -> HO -> HF with the small block subtracted and added again."""
import sys, argparse, numpy as np

def read_arma(fn):
    with open(fn, "rb") as f:
        assert f.readline().strip() == b"ARMA_MAT_BIN_FN008"
        r, c = map(int, f.readline().split())
        return np.fromfile(f, dtype="<f8", count=r * c).reshape((c, r)).T

def orbits(emax):
    o = []
    for N in range(emax + 1):
        for l in range(N, -1, -2):
            n = (N - l) // 2
            for j2 in sorted({2 * l - 1, 2 * l + 1} - {-1}, reverse=True):
                for tz2 in (-1, 1): o.append((n, l, j2, tz2))
    return o

def read_obdm(fn, orb):
    d = len(orb); g = np.zeros((d, d))
    for line in open(fn):
        if line.startswith("#") or not line.strip(): continue
        t = line.split(); i, j, l, j2, tz2, ni, nj = map(int, t[:7])
        assert orb[i] == (ni, l, j2, tz2) and orb[j] == (nj, l, j2, tz2), ("orbit mismatch", fn, line)
        g[i, j] = g[j, i] = float(t[7])
    return g

def write_obdm(fn, g, orb):
    with open(fn, "w") as f:
        f.write("# One-body density matrix gamma_ij = <Psi| 0.5 (a^dag_i a_j + a^dag_j a_i) |Psi>, per m-substate\n")
        f.write("# i  j  l  j2  tz2  n_i  n_j  gamma_ij\n")
        for i, (ni, l, j2, tz2) in enumerate(orb):
            for j, (nj, lj, jj, tj) in enumerate(orb):
                if j < i or (lj, jj, tj) != (l, j2, tz2): continue
                f.write("%d %d %d %d %d %d %d %.14e\n" % (i, j, l, j2, tz2, ni, nj, g[i, j]))

def embed(M, small, big):
    idx = {o: k for k, o in enumerate(big)}
    m = np.array([idx[o] for o in small])
    R = np.zeros((len(big), len(big))); R[np.ix_(m, m)] = M
    return R

def main():
    a = argparse.ArgumentParser()
    a.add_argument("--big-dens", required=True); a.add_argument("--big-C", required=True)
    a.add_argument("--big-emax", type=int, required=True)
    a.add_argument("--small-C", required=True); a.add_argument("--small-emax", type=int, required=True)
    a.add_argument("--small-mp2", required=True); a.add_argument("--small-imsrg")
    a.add_argument("--out", required=True); a.add_argument("--zero-delta", action="store_true")
    o = a.parse_args()
    if not o.zero_delta and not o.small_imsrg: a.error("--small-imsrg needed without --zero-delta")
    B = orbits(o.big_emax); S = orbits(o.small_emax)
    CB = read_arma(o.big_C); CS = read_arma(o.small_C)
    assert CB.shape == (len(B),) * 2 and CS.shape == (len(S),) * 2, (CB.shape, CS.shape)
    gB = read_obdm(o.big_dens, B); gM = read_obdm(o.small_mp2, S)
    gI = gM if o.zero_delta else read_obdm(o.small_imsrg, S)
    rho_ho = CB @ gB @ CB.T                       # big MP2 in HO
    msub = embed(CS @ gM @ CS.T, S, B)            # small MP2 in HO
    if o.zero_delta:
        rho_ho = rho_ho - msub + msub
    else:
        rho_ho = rho_ho + embed(CS @ (gI - gM) @ CS.T, S, B)
    g = CB.T @ rho_ho @ CB
    asym = np.abs(g - g.T).max()
    # leakage outside (l,j2,tz2) blocks
    blk = np.array([(l, j, t) for (_, l, j, t) in B]); same = (blk[:, None, :] == blk[None, :, :]).all(2)
    leak = np.abs(g * ~same).max()
    g = 0.5 * (g + g.T)
    w = np.array([x[2] + 1 for x in B], float); tz = np.array([x[3] for x in B])
    Z = (w * np.diag(g))[tz == -1].sum(); N = (w * np.diag(g))[tz == 1].sum()
    ev = np.linalg.eigvalsh(g * same).min()
    write_obdm(o.out, g, B)
    print("%s: trace Z=%.10f N=%.10f  min eigenvalue=%.6e  max asymmetry=%.3e  max out-of-block=%.3e"
          % (o.out, Z, N, ev, asym, leak))
main()
