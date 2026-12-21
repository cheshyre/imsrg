"""Additive estimate for E(N7): E(IMSRG(2), large e_small) + dE_N7(small e_small), against the direct N7 run.
Error of the estimate = dE_N7(small) - dE_N7(large). Reads last 'Core Energy' of out.txt, only runs with rc 0. keV."""
import re
R = '/pscratch/sd/h/heinzm/nat-study/runs/Q3/'
def E(*ds):
    for d in ds:
        try:
            if open(R + d + '/rc').read().strip() != '0': continue
            m = re.findall(r'Core Energy = (\S+)', open(R + d + '/out.txt', errors='ignore').read())
            if m: return float(m[-1])
        except OSError: pass
def show(name, i2, n7, bases, es):
    print('\n' + name + '\n  basis  dE_N7 (MeV) at e_small', es, '| steps of dE_N7 (keV) | steps of E(IMSRG(2)) (keV)')
    for b in bases:
        I = [E(*i2(b, e)) for e in es]; N = [E(*n7(b, e)) for e in es]
        d = [None if None in (x, y) else y - x for x, y in zip(I, N)]
        f = lambda v: [None if None in (x, y) else round((y - x) * 1e3, 1) for x, y in zip(v, v[1:])]
        print('  %-6s' % b, [None if x is None else round(x, 4) for x in d], f(d), f(I))
X = ['B1x10', 'B4x10', 'B2x10', 'B5x10', 'B3x10']
Oi = lambda b, e: ('q3-nnlo-a/i2-O16sat-%s-e%d' % (b, e), 'q3-nnlo-e10/i2-O16sat-%s-e%d' % (b, e))
for t, x in ((4, 12), (4, 9), (6, 9)):
    show('16O NNLOsat (%d,%d) split' % (t, x), Oi, lambda b, e: tuple('%s/n7-O16sat-%s-e%d-t%d-E%d' % (s, b, e, t, x) for s in ('q3-nnlo-a', 'q3-nnlo-b', 'q3-nnlo-e10')), X, [4, 6, 8, 10])
show('16O NNLOsat (4,12) unsplit', lambda b, e: ('q3-nnlo-ns/wns-i2-O16sat-%s-e%d' % (b, e),), lambda b, e: ('q3-nnlo-ns/wns-n7-O16sat-%s-e%d-t4-E12' % (b, e),), X[:4], [4, 6, 8])
show('16O EM1.8/2.0 (4,12) unsplit', lambda b, e: ('q3-em-ns/wns-i2-O16-%s-e%d' % (b, e),), lambda b, e: ('q3-em-ns/wns-n7-O16-%s-e%d-t4-E12' % (b, e),), X[:4], [4, 6, 8])
show('40Ca NNLOsat (4,9) split', lambda b, e: ('q3-ca-nnlo2/i2-Ca40sat-%s-e%d' % (b, e), 'q3-nnlo-e10/i2-Ca40sat-%s-e%d' % (b, e)), lambda b, e: ('q3-ca-nnlo2/n7-Ca40sat-%s-e%d-t4-E9' % (b, e), 'q3-nnlo-e10/n7-Ca40sat-%s-e%d-t4-E9' % (b, e)), X, [6, 8, 10])
for t, x in ((4, 12), (4, 9), (6, 9), (6, 12)):
    show('16O EM1.8/2.0 e_big 14 (%d,%d) split' % (t, x), lambda b, e: ('q3-l4/i2-O16-%s-e%d' % (b, e),), lambda b, e: tuple('%s/n7-O16-%s-e%d-t%d-E%d' % (s, b, e, t, x) for s in ('q3-l4', 'q3-l4-xl6', 'q3-l4-xl8')), ['B4x14', 'B5x14'], [4, 6, 8, 10])
