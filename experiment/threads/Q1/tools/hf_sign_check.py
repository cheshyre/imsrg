#!/usr/bin/env python3
"""Direct test of the HF orbit signs of an MP2 / IMSRG(2) pair.
Usage: hf_sign_check.py MP2_RUN_DIR IMSRG_RUN_DIR
C_HO2HF.mat (Armadillo binary, column major) of the MP2 run against the HF wave
functions printed in out.txt of both runs. Reports the largest difference and the
number of orbits with the opposite sign (overlap < 0)."""
import sys, glob, re
import numpy as np

def table(d):
    rows, on = {}, False
    for line in open(d + '/out.txt', errors='replace'):
        if 'HF Single particle energies and wave functions' in line: on = True; continue
        if on and '|' in line:
            a, b = line.split('|')
            if a.strip().startswith('i:'): continue
            q = a.replace(':', ' ').split()
            rows[int(q[0])] = (tuple(map(int, q[1:5])), np.array(b.split(), float))
        elif on and rows: break
    return rows

def mat(d):
    raw = open(glob.glob(d + '/*C_HO2HF.mat')[0], 'rb').read()
    h1, h2, body = raw.split(b'\n', 2)
    assert h1 == b'ARMA_MAT_BIN_FN008', h1
    n, m = map(int, h2.split())
    return np.frombuffer(body[:8 * n * m]).reshape((n, m), order='F')

mp2, ims = sys.argv[1:3]
C, T, S = mat(mp2), table(ims), table(mp2)
def cmp(ref, name):
    dmax, flips, best = 0., 0, None
    for i, (q, v) in T.items():
        w = ref(i, q)
        k = min(len(v), len(w))
        assert k == len(v), (i, q, len(v), len(w))
        dmax = max(dmax, abs(v - w).max()); flips += float(v @ w) < 0
    print(f'{name}: orbits {len(T)} max|diff| {dmax:.2e} opposite sign {flips}')
chan = {}
for i, (q, v) in T.items(): chan.setdefault(q[1:], []).append((q[0], i))
idx = {c: [i for _, i in sorted(x)] for c, x in chan.items()}
assert len(T) == len(C)
cmp(lambda i, q: C[idx[q[1:]], i], 'C_HO2HF(MP2) vs printed(IMSRG2)')
if len(S) == len(T): cmp(lambda i, q: S[i][1], 'printed(MP2) vs printed(IMSRG2)')
