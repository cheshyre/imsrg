#!/usr/bin/env python3
"""Turn the '( cd <run dir> && ... ) &' lines of a bundle script into small shared-QOS scripts.
Usage: shared_split.py <bundle script> <runs per job> <time limit s> -> writes <set>/sh_NN.sh, prints the paths.
Binary and arguments are copied unchanged; 8 threads, 16 logical cpus, runs one after the other, rc=0 runs skipped."""
import os, re, sys
src, per, lim = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
base = os.path.dirname(os.path.abspath(src))
runs = [l.rstrip() for l in open(src) if l.startswith("( cd ")]
tmo = (lim - 120) // per
for k in range(0, len(runs), per):
    p = os.path.join(base, "sh_%02d.sh" % (k // per))
    with open(p, "w") as f:
        f.write("#!/bin/bash\n# D2 shared_split.py from %s: %d runs in sequence, 8 threads\nexport OMP_PLACES=cores OMP_PROC_BIND=close\n"
                % (os.path.basename(src), len(runs[k:k + per])))
        for l in runs[k:k + per]:
            d = l.split()[2]
            os.makedirs(os.path.join(d, "scr"), exist_ok=True)  # hand-made sets lack it (prodreg, cycle 11)
            l = re.sub(r"taskset -c \S+ ", "", l)
            l, a = re.subn(r"OMP_NUM_THREADS=\d+", "OMP_NUM_THREADS=8", l)
            l, b = re.subn(r"timeout \d+", "timeout %d" % tmo, l)
            assert a == 1 and b == 1 and l.endswith("&"), l
            f.write('[ "$(cat %s/rc 2>/dev/null)" = 0 ] || %s\n' % (d, l[:-1].rstrip()))
    os.chmod(p, 0o755)
    print(p)
