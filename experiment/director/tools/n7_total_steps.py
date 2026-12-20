"""Total energies E(IMSRG(2)) and E(N7), 16O, x10 bases and EM1.8/2.0 at e_big 14, read from out.txt."""
import re, os
R = '/pscratch/sd/h/heinzm/nat-study/runs/Q3/'
def E(d):
    d = R + d
    try:
        if open(d + '/rc').read().strip() != '0': return None
        t = open(d + '/out.txt', errors='ignore').read()
    except OSError: return None
    m = re.findall(r'Core Energy = (\S+)', t)
    return float(m[-1]) if m else None
def k(x, y): return '     --' if None in (x, y) else '%8.1f' % ((y - x) * 1e3)
def block(name, i2, n7s, bases, ref):
    print('\n' + name)
    T = {}
    for lab, pat in [('IMSRG(2)', i2)] + n7s:
        for b in bases:
            for e in (4, 6, 8): T[lab, b, e] = E(pat(b, e))
        for b in bases:
            print('%-9s %-5s E4/6/8 %s | step 4-6, 6-8 (keV) %s %s' % (lab, b, [T[lab, b, e] for e in (4, 6, 8)],
                  k(T[lab, b, 4], T[lab, b, 6]), k(T[lab, b, 6], T[lab, b, 8])))
        for a, b in ref:
            print('   %s-%s at e4/6/8 (keV)' % (a, b), *[k(T[lab, b, e], T[lab, a, e]) for e in (4, 6, 8)])
X = ['B1x10', 'B4x10', 'B2x10', 'B5x10', 'B3x10']; P = [('B4x10', 'B1x10'), ('B5x10', 'B2x10'), ('B5x10', 'B3x10')]
a = lambda t, en: (lambda b, e: ('q3-nnlo-b' if e == 8 and en == 9 else 'q3-nnlo-a') + '/n7-O16sat-%s-e%d-t%d-E%d' % (b, e, t, en))
block('NNLOsat, default splitting', lambda b, e: 'q3-nnlo-a/i2-O16sat-%s-e%d' % (b, e),
      [('(4,12)', a(4, 12)), ('(4,9)', a(4, 9)), ('(6,9)', a(6, 9))], X, P)
for n, s, t in (('NNLOsat', 'q3-nnlo-ns', 'O16sat'), ('EM1.8/2.0', 'q3-em-ns', 'O16')):
    block(n + ', no splitting', lambda b, e: '%s/wns-i2-%s-%s-e%d' % (s, t, b, e),
          [('(4,12)', lambda b, e: '%s/wns-n7-%s-%s-e%d-t4-E12' % (s, t, b, e))], X[:4], P[:2])
