#!/usr/bin/env python3
"""Memory and cost of Q3's cut runs against uncut partners. Writes data/mem-q3cut-cycle20.csv.
mem_now_max = largest value of the flow column before '/', mem_peak = last value after '/' (MB as printed)."""
import glob, os, re
R='/pscratch/sd/h/heinzm/nat-study/runs/Q3/'
ds=sorted(glob.glob(R+'q3-l3p2-m/n7-O16-B?x8-e6-t4-E12')+glob.glob(R+'q3-l3p5-m/n7-O16-B?x10-e6-t6-E12')+glob.glob(R+'q3-cut[12]/c*-n7-O16-*'))
out=['run,rc,rows,s,E,elements,bytes_per_op,mem_now_max_MB,mem_peak_MB,maxrss_GB,wall,dir']
for d in ds:
    rows=[]
    for f in glob.glob(d+'/*.flow_Rank0'):
        for l in open(f):
            t=l.split()
            if len(t)>=18 and t[0].isdigit(): rows.append(t)
    if not rows: continue
    txt=open(d+'/out.txt',errors='replace').read()
    m=re.findall(r'elements=(\d+) bytes=(\d+)',txt); el,by=m[-1] if m else ('','')
    rc=open(d+'/rc').read().strip() if os.path.exists(d+'/rc') else 'none'
    tm=open(d+'/time.txt').read() if os.path.exists(d+'/time.txt') else ''
    rss=re.search(r'Maximum resident.*: (\d+)',tm); w=re.search(r'm:ss\): (\S+)',tm)
    out.append(','.join([d[len(R):],rc,str(len(rows)),rows[-1][1],rows[-1][2],el,by,'%.0f'%max(float(t[15]) for t in rows),rows[-1][17],'%.2f'%(int(rss[1])/1048576) if rss else '',w[1] if w else '',d]))
open('data/mem-q3cut-cycle20.csv','w').write('\n'.join(out)+'\n')
