#!/usr/bin/env python3
"""Independent count of three-body kets and stored matrix elements (D2 check 5).

Sources used (see knowledge/three-body-storage.md and ThreeBodyStorage_pn.cc Allocate):
 - Orbit order (ModelSpace::Init, ModelSpace.cc:~520-545): N=0..emax; l=N,N-2,..,0; j2=2l+1 then 2l-1 (if >0);
   tz2 = -1 (proton) then +1 (neutron); index = running counter. orbit energy e = 2n+l = N.
 - Kets: p<=q<=r among orbits with e<=emax3b; keep if e_p+e_q+e_r <= e3max; Jpq from |jp-jq| to jp+jq;
   skip p==q with odd Jpq; skip p==q==r with j=1/2.
 - Channels (twoJ, parity, twoTz): parity of l-sum, twoTz = sum tz2, |Jpq-jr| <= J <= Jpq+jr.
 - Elements: scalar operator (rank_J=rank_T=0, parity 0) => only bra channel == ket channel,
   n(n+1)/2 per channel; element type double = 8 bytes.
Exclusion rules of the C++ code, implemented here (read from ModelSpace::Setup3bKets, ModelSpace.cc:1437-1480, and
ThreeBodyChannel::CheckChannel_ket, ThreeBodyChannel.cc:53-70); the last four are applied per (ket, twoJ) with --pauli (default):
 R1 orbits only with e=2n+l <= emax_3body (AddOrbit, ModelSpace.cc:1193); R2 p<=q<=r by orbit index and e_p+e_q+e_r <= E3max;
 R3 Jpq from |jp-jq| to jp+jq; skip p==q with odd Jpq; skip p==q==r with j=1/2;
 R4 channel twoJ = 1..6*emax_3body+1 (odd), parity, twoTz=-3..3; triangle |2Jpq-jr|<=twoJ<=2Jpq+jr;
 R5 (CheckChannel_ket) twoJ == jp+jq+jr (2j values) and any two of p,q,r equal -> excluded;
 R6 p==q and |twoJ - jr| == 2*jp -> excluded;  R7 q==r and |twoJ - jp| == 2*jq -> excluded;
 R8 p==q==r and twoJ > 3*jp - 3 -> excluded.
Code-comparable number = "kets" of the COUNT line (sum over channels of kets) with --pauli --jcap doc.
E3max default is the parameter e3max=12 (Parameters.hh:149), so for emax<=4 the cut min(.,3*emax) is not active unless
e3max_imsrg is given; without emax_*_imsrg the count is taken in the HF model space (emax, emax_3body=emax, E3max=12).
ASSUMPTIONS (not settled from the allowed sources):
 (a) [superseded: R5-R8 are now modelled with --pauli, default on; --no-pauli restores the earlier upper bound.]
 (b) Channel list is twoJ=1..6*emax3b+1 (doc). Kets with larger twoJ are in Kets3 but in no channel, so they are
     not counted in the default (--jcap doc). With --jcap full the twoJ cap is 6*emax3b+3 (3*jmax_max).
 (c) Hole occupations for --reference O16: protons and neutrons 0s1/2, 0p3/2, 0p1/2 occupied (occ=1), rest 0.
 (d) Metrics (keep if): occnat: prod n(1-n) >= eps (|n| used); thesis: prod ntilde >= eps, ntilde = 1-n holes
     (occ>=0.5 in reference sense: n_ref=1), n particles (n_ref=0); dE: sum |e_i-eF(tz)| <= eps with e=2n+l and
     eF(tz) = highest e of reference-occupied orbit of that tz ("old" rule, --dE-rule old). Default "code" rule
     (ThreeBodyCut.cc:61-65, ModelSpace::FindEFermi ModelSpace.cc:1224-1260): eF = 0.5*(e_hole_max + e_particle_min)
     = 1.5 for O16, and kept = sum |e_i-eF(tz)| <= eps, over orbits e<=emax_3body, e_p+e_q+e_r <= E3max.
Triples file: lines 'p q r' (orbit indices, p<=q<=r), '#' comments.
"""
import argparse, sys
from collections import defaultdict


def orbits(emax):
    out = []
    for N in range(emax + 1):
        for l in range(N, -1, -2):
            n = (N - l) // 2
            for j2 in (2 * l + 1, 2 * l - 1):
                if j2 <= 0:
                    continue
                for tz2 in (-1, 1):
                    out.append(dict(idx=len(out), n=n, l=l, j2=j2, tz2=tz2, e=2 * n + l))
    return out


def ref_occ(o, reference="O16"):
    if reference != "O16":
        raise SystemExit("only O16 reference implemented")
    return 1.0 if (o["e"] == 0 or (o["e"] == 1 and o["l"] == 1)) else 0.0


def triple_kept(trip, orbs, occ, ref, metric, eps, eF):
    if metric == "none":
        return True
    os_ = [orbs[i] for i in trip]
    if metric == "occnat":
        pr = 1.0
        for o in os_:
            n = abs(occ[o["idx"]]); pr *= n * (1 - n)
        return pr >= eps
    if metric == "thesis":
        pr = 1.0
        for o in os_:
            n = occ[o["idx"]]
            pr *= (1 - n) if ref[o["idx"]] > 0.5 else n
        return pr >= eps
    if metric == "dE":
        return sum(abs(o["e"] - eF[o["tz2"]]) for o in os_) <= eps
    raise SystemExit("unknown metric " + metric)


def count(emax, emax3b, e3max, metric="none", eps=0.0, occ_file=None, triples_in=None,
          triples_out=None, jcap="doc", full_too=True, pauli=True, dE_rule="code"):
    orbs = orbits(emax)
    ref = {o["idx"]: ref_occ(o) for o in orbs}
    occ = dict(ref)
    if occ_file:
        for line in open(occ_file):
            s = line.split("#")[0].split()
            if len(s) >= 2:
                occ[int(s[0])] = float(s[1])
    eF = {tz: max(o["e"] for o in orbs if o["tz2"] == tz and ref[o["idx"]] > 0.5) for tz in (-1, 1)}
    if dE_rule == "code":
        # ModelSpace::FindEFermi (ModelSpace.cc:1224-1260): highest hole e, then if that orbit is full (occ>0.99)
        # eF = 0.5*(e_hole_max + e_particle_min) over particle orbits of the same tz (reference occupations 0).
        for tz in (-1, 1):
            pm = [o["e"] for o in orbs if o["tz2"] == tz and ref[o["idx"]] < 0.5]
            eF[tz] = 0.5 * (eF[tz] + (min(pm) if pm else eF[tz]))
    space = [o for o in orbs if o["e"] <= emax3b]
    kept_list = None
    if triples_in:
        kept_list = set()
        for line in open(triples_in):
            s = line.split("#")[0].split()
            if len(s) >= 3:
                kept_list.add(tuple(sorted(int(x) for x in s[:3])))
    twoJmax = 6 * emax3b + (1 if jcap == "doc" else 3)
    ch = defaultdict(int)       # (twoJ,parity,twoTz) -> kets, with cut
    ch_full = defaultdict(int)  # same without metric cut
    kept_triples = []
    for a, p in enumerate(space):
        for b in range(a, len(space)):
            q = space[b]
            for c in range(b, len(space)):
                r = space[c]
                if p["e"] + q["e"] + r["e"] > e3max:
                    continue
                trip = (p["idx"], q["idx"], r["idx"])
                keep = (trip in kept_list) if kept_list is not None else \
                    triple_kept(trip, orbs, occ, ref, metric, eps, eF)
                if keep:
                    kept_triples.append(trip)
                par = (p["l"] + q["l"] + r["l"]) % 2
                tz = p["tz2"] + q["tz2"] + r["tz2"]
                for Jpq2 in range(abs(p["j2"] - q["j2"]), p["j2"] + q["j2"] + 1, 2):
                    if p["idx"] == q["idx"] and (Jpq2 // 2) % 2 == 1:
                        continue
                    if p["idx"] == q["idx"] == r["idx"] and p["j2"] == 1:
                        continue
                    for J2 in range(abs(Jpq2 - r["j2"]), Jpq2 + r["j2"] + 1, 2):
                        if J2 > twoJmax:
                            continue
                        if pauli:
                            jp, jq, jr = p["j2"], q["j2"], r["j2"]
                            pq, qr = p["idx"] == q["idx"], q["idx"] == r["idx"]
                            if J2 == jp + jq + jr and (pq or qr or p["idx"] == r["idx"]):
                                continue
                            if pq and abs(J2 - jr) == 2 * jp:
                                continue
                            if qr and abs(J2 - jp) == 2 * jq:
                                continue
                            if pq and qr and J2 > 3 * jp - 3:
                                continue
                        ch_full[(J2, par, tz)] += 1
                        if keep:
                            ch[(J2, par, tz)] += 1
    def tot(d):
        k = sum(d.values()); el = sum(n * (n + 1) // 2 for n in d.values())
        return len(d), k, el, 8 * el
    if triples_out:
        with open(triples_out, "w") as f:
            f.write("# p q r  (orbit indices, p<=q<=r) emax=%d emax3b=%d e3max=%d metric=%s eps=%g\n" %
                    (emax, emax3b, e3max, metric, eps))
            for t in kept_triples:
                f.write("%d %d %d\n" % t)
    return tot(ch), tot(ch_full), len(kept_triples)


def selftest():
    # emax=0: orbits 0=0s1/2 p, 1=0s1/2 n. (0,0,0),(1,1,1) excluded (p==q==r, j=1/2).
    # (0,0,1): p==q so only Jpq=0 (Jpq=1 odd excluded); jr=1/2 -> twoJ=1; twoTz=-1: 1 ket.
    # (0,1,1): Jpq=0 -> twoJ=1; Jpq=1 -> twoJ=1,3; twoTz=+1: 3 kets (2 in twoJ=1, 1 in twoJ=3).
    # doc cap twoJ<=6*0+1=1: channels (1,0,-1):1 ket, (1,0,+1):2 kets -> channels=2 kets=3 elements=1+3=4 bytes=32.
    # full cap (twoJ<=3): adds (3,0,+1):1 ket -> channels=3 kets=4 elements=5 bytes=40.
    a, _, _ = count(0, 0, 0, jcap="doc", pauli=False)
    assert a == (2, 3, 4, 32), a
    b, _, _ = count(0, 0, 0, jcap="full", pauli=False)
    assert b == (3, 4, 5, 40), b
    print("PASS")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--emax", type=int); ap.add_argument("--emax3b", type=int); ap.add_argument("--e3max", type=int)
    ap.add_argument("--occ"); ap.add_argument("--reference", default="O16")
    ap.add_argument("--metric", default="none", choices=["none", "occnat", "thesis", "dE"])
    ap.add_argument("--eps", type=float, default=0.0)
    ap.add_argument("--triples-out"); ap.add_argument("--triples-in")
    ap.add_argument("--jcap", default="doc", choices=["doc", "full"])
    ap.add_argument("--no-pauli", action="store_true")
    ap.add_argument("--dE-rule", default="code", choices=["code", "old"])
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest(); sys.exit(0)
    if None in (a.emax, a.emax3b, a.e3max):
        ap.error("need --emax --emax3b --e3max")
    (c, k, el, by), (cf, kf, elf, byf), nt = count(a.emax, a.emax3b, a.e3max, a.metric, a.eps, a.occ,
                                                   a.triples_in, a.triples_out, a.jcap, pauli=not a.no_pauli, dE_rule=a.dE_rule)
    print("COUNT channels=%d kets=%d elements=%d bytes=%d" % (c, k, el, by))
    print("TOTAL_NO_CUT channels=%d kets=%d elements=%d bytes=%d" % (cf, kf, elf, byf))
    print("KEPT_TRIPLES %d" % nt)
