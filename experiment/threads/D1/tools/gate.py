#!/usr/bin/env python3
"""gate.py <run dir> [expected E0]: exit 0 only if the run ended with rc 0, has a Core Energy line,
read its density completely (if it read one), and matches E0 (last flow line) within 1e-6 MeV."""
import re, sys
d = sys.argv[1]
rc = open(d + "/rc").read().strip()
e0 = core = None
bad = []
for l in open(d + "/out.txt", errors="replace"):
    m = re.match(r"\s+\d+\s+[\d.]+\s+(-?\d+\.\d+)\s+-?\d+\.\d+", l)
    if m and core is None:
        e0 = float(m.group(1))
    if l.startswith("Core Energy"):
        core = l.strip()
    m = re.search(r"ReadDensityMatrix: read (\d+) entries .*skipped (\d+)", l)
    if m and (int(m.group(1)) == 0 or int(m.group(2)) != 0):
        bad.append("density entries read %s, skipped %s" % m.groups())
if rc != "0":
    bad.append("rc " + rc)
if core is None:
    bad.append("no Core Energy line")
if len(sys.argv) > 2 and (e0 is None or abs(e0 - float(sys.argv[2])) > 1e-6):
    bad.append("E0 %s, expected %s" % (e0, sys.argv[2]))
print("GATE", "FAIL: " + "; ".join(bad) if bad else "PASS", "E0 =", e0)
sys.exit(1 if bad else 0)
