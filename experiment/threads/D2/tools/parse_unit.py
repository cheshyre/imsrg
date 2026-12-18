#!/usr/bin/env python3
"""parse_unit.py <run_dir> <build> > out.csv
One row per (log, commutator) from unit_test logs (modes mscheme, ref, proj). Streams each log line by line.
CRLF line ends like data/unit-ketscan.csv.
Columns: run_dir,run,list,n_triples,build,mode,comm,sum_m,sum_J,err,result,rc,d0,d1,d2,d3,norm3,n3kept,norm0,norm1,norm2
 norm0,norm1,norm2 only in logs of builds that print them (else blank); result keeps PASS|FAIL, a trailing TRIVIAL is written as PASS-TRIVIAL / FAIL-TRIVIAL.
 mscheme: sum_m,sum_J,err from 'Mscheme_Test_<comm>  sum_m, sum_J = a b    summed error = e  => PASS|FAIL'
 ref:     same line shape with 'sum_ref, sum_opt = a b' (a,b go into sum_m,sum_J columns; mode column says ref)
 proj:    'PROJ <comm> d0= d1= d2= d3= norm3= n3kept= PASS|FAIL'; err = max(d0..d3); sum_m,sum_J blank
list: basename of kept_file= in run_unit.sh for that log's command line, else 'random<frac>_s<seed>' / blank.
n_triples: 'KEPT triples=N' line, else blank. rc: last 'rc=' line, blank if none (log incomplete)."""
import sys, os, re, csv, glob
rd, build = sys.argv[1].rstrip("/"), sys.argv[2]
HDR = "run_dir,run,list,n_triples,build,mode,comm,sum_m,sum_J,err,result,rc,d0,d1,d2,d3,norm3,n3kept,norm0,norm1,norm2".split(",")
# map run name -> command-line options from run_unit.sh
cmds = {}
sh = os.path.join(rd, "run_unit.sh")
if os.path.exists(sh):
    for ln in open(sh, errors="replace"):
        t = ln.split()
        if len(t) > 2 and t[0] == "run": cmds[t[1]] = t[2:]
def listname(run):
    opts = dict(x.split("=", 1) for x in cmds.get(run, []) if "=" in x)
    if "kept_file" in opts: return os.path.basename(opts["kept_file"])
    if "kept_random" in opts: return f"random{opts['kept_random']}_s{opts.get('seed','')}"
    return ""
ms_rx = re.compile(r"^\s+(\S+)\s+sum_(?:m|ref), sum_(?:J|opt) = (\S+) (\S+)\s+summed error = (\S+)\s+=> (PASS|FAIL)")
pj_rx = re.compile(r"^PROJ (\w+) d0=(\S+) d1=(\S+) d2=(\S+) d3=(\S+)(?: norm0=(\S+) norm1=(\S+) norm2=(\S+))? norm3=(\S+) n3kept=(\d+) (PASS|FAIL)( TRIVIAL)?")
def comm(tag):
    m = re.search(r"comm\w+", tag); return m.group(0) if m else tag
w = csv.writer(sys.stdout); w.writerow(HDR)
for log in sorted(glob.glob(os.path.join(rd, "*.log"))):
    run = os.path.basename(log)[:-4]
    if run.startswith("slurm"): continue
    mode, ntr, rc, rows = "", "", "", []
    for line in open(log, errors="replace"):
        c = line[:1]
        if c == "S" and line.startswith("SETUP"):
            m = re.search(r"mode=(\w+)", line); mode = m.group(1) if m else mode
        elif c == "K" and line.startswith("KEPT"):
            m = re.search(r"triples=(\d+)", line); ntr = m.group(1) if m else ntr
        elif c == "r" and line.startswith("rc="): rc = line.strip()[3:]
        elif c == "P" and line.startswith("PROJ"):
            m = pj_rx.match(line)
            if m:
                g = m.groups(); err = max(float(x) for x in g[1:5])
                res = g[10] + ("-TRIVIAL" if g[11] else "")
                rows.append([comm(g[0]), "", "", f"{err:.6g}", res, *g[1:5], g[8], g[9], g[5] or "", g[6] or "", g[7] or ""])
            else: rows.append([comm(line.split()[1]), "", "", "", "FAIL", "", "", "", "", "", "", "", "", ""])
        elif c == " ":
            m = ms_rx.match(line)
            if m:
                g = m.groups(); rows.append([comm(g[0]), g[1], g[2], g[3], g[4], "", "", "", "", "", "", "", "", ""])
    for r in rows:
        w.writerow([rd, run, listname(run), ntr, build, mode, r[0], r[1], r[2], r[3], r[4], rc] + r[5:])
