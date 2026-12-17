#!/usr/bin/env python3
"""Classify 'Trouble' mismatch lines of a unit_test mscheme log (build 628d4c0) against the kept list.
Usage: classify_unit.py <log> [kept_random_fraction seed]   (He4 emax=2 orbit order, e3max=6 default)
The kept list is regenerated as in src/unit_test.cc:52-72: std::mt19937_64(seed), one uniform_real<double> draw per
triple a<=b<=c over orbits 0..11 (all have e<=emax_3body=2), E3<=e3max; kept if u<frac.
Orbit index -> e: 0,1 ->0 ; 2..5 ->1 ; 6..11 ->2 (ModelSpace.cc:519-531 loop order, He4 emax=2).
Only comm133ss (and comm223ss) Trouble lines carry bra/ket triples (ijk,lmn); comm231ss/132ss/232ss/331ss lines
carry only 1b/2b output indices, so they are counted but cannot be classified per triple."""
import re, sys, collections

class MT64:
    def __init__(s, seed):
        s.mt = [0]*312; s.mt[0] = seed & (2**64-1)
        for i in range(1, 312):
            s.mt[i] = (6364136223846793005*(s.mt[i-1] ^ (s.mt[i-1] >> 62)) + i) & (2**64-1)
        s.idx = 312
    def gen(s):
        if s.idx >= 312:
            for i in range(312):
                x = (s.mt[i] & 0xFFFFFFFF80000000) | (s.mt[(i+1) % 312] & 0x7FFFFFFF)
                v = s.mt[(i+156) % 312] ^ (x >> 1)
                if x & 1: v ^= 0xB5026F5AA96619E9
                s.mt[i] = v
            s.idx = 0
        y = s.mt[s.idx]; s.idx += 1
        y ^= (y >> 29) & 0x5555555555555555
        y ^= (y << 17) & 0x71D67FFFEDA60000
        y ^= (y << 37) & 0xFFF7EEE000000000
        y ^= y >> 43
        return y & (2**64-1)

E = lambda o: 0 if o < 2 else (1 if o < 6 else 2)
E3MAX, EMAX3 = 6, 2

def kept_set(frac, seed):
    g = MT64(seed); kept = set(); total = 0
    for a in range(12):
        for b in range(a, 12):
            for c in range(b, 12):
                if E(a)+E(b)+E(c) > E3MAX: continue
                total += 1
                u = g.gen() / 2.0**64
                if u >= 1.0: u = 1 - 2**-53
                if u < frac: kept.add((a, b, c))
    return kept, total

def main():
    log = sys.argv[1]
    kept = None
    if len(sys.argv) > 3:
        kept, total = kept_set(float(sys.argv[2]), int(sys.argv[3]))
        print(f"regenerated kept list: {len(kept)} of {total}")
    cnt = collections.Counter(); res = collections.defaultdict(collections.Counter)
    rx = re.compile(r"^Trouble in Mscheme_Test_(comm\w+)\s+i,j,k,l,m,n = (\d+) (\d+) (\d+) (\d+) (\d+) (\d+)")
    for line in open(log, errors="replace"):
        if not line.startswith("Trouble in"): continue
        name = line.split()[2].replace("Mscheme_Test_", "")
        cnt[name] += 1
        m = rx.match(line)
        if not m: continue
        v = list(map(int, m.groups()[1:])); bra, ket = tuple(sorted(v[:3])), tuple(sorted(v[3:]))
        def out_e(t): return sum(E(x) for x in t) > E3MAX or any(E(x) > EMAX3 for x in t)
        def out_k(t): return kept is not None and t not in kept
        cls = []
        if out_e(bra) or out_e(ket): cls.append("outside_e3max")
        if out_k(bra) or out_k(ket): cls.append("outside_kept")
        res[name]["+".join(cls) if cls else "inside"] += 1
        # repeated orbit with j=1/2 (orbits 0,1,4,5,10,11) in bra or ket
        j12 = {0, 1, 4, 5, 10, 11}
        if any(t.count(x) >= 2 and x in j12 for t in (bra, ket) for x in set(t)): res[name]["has_repeated_j1/2_orbit"] += 1
    for k, n in sorted(cnt.items()):
        print(f"{k}: {n} Trouble lines; triple classification:", dict(res[k]) if k in res else "not available (1b/2b output indices only)")
main()
