#!/usr/bin/env python3
"""Q1-6-C: MP2 density checks at e10/e12, MP2 vs B0 at e10, emax dependence. Writes CSVs, prints tables."""
import os, re, csv, subprocess
L='/pscratch/sd/h/heinzm/nat-study/threads/Q1/lead/experiment/threads/Q1'
R='/pscratch/sd/h/heinzm/nat-study/runs/Q1'
runs={ 'O16_e10':(R+'/mp2e10/O16_EM1820_MP2_e10','O16_EM1820_MP2_e10'),
 'O16_e12':(R+'/mp2e10/O16_EM1820_MP2_e12','O16_EM1820_MP2_e12'),
 'Ca40_e10':(R+'/mp2e10/Ca40_EM1820_MP2_e10','Ca40_EM1820_MP2_e10'),
 'Ca48_e10':(R+'/mp2e10/Ca48_EM1820_MP2_e10','Ca48_EM1820_MP2_e10')}
B0=R+'/d10/O16_EM1820_B0_ebig10_edens10'
ZN={'O16':(8,8),'Ca40':(20,20),'Ca48':(20,28)}
def obdm(d):
    f=[x for x in os.listdir(d) if x.endswith('_OBDM.dat')][0]
    diag={}; occ={}; st=False
    for line in open(d+'/'+f):
        if line.startswith('# Occupation numbers'): st=True; continue
        if line.startswith('#'):
            if st:
                t=line[1:].split()
                try: l,j2,tz=int(t[0]),int(t[1]),int(t[2])
                except ValueError: continue
                occ[(l,j2,tz)]=[float(x) for x in t[3:]]
            continue
        t=line.split()
        if t[0]==t[1]:
            j2,tz=int(t[3]),int(t[4]); diag[tz]=diag.get(tz,0)+(j2+1)*float(t[7])
    return occ,diag
def ehf(d):
    for line in open(d+'/out.txt'):
        m=re.match(r'EHF\s*=\s*(\S+)',line)
        if m: return m.group(1)
def write_occ(path,items):
    with open(path,'w',newline='') as fh:
        w=csv.writer(fh); w.writerow(['run','rundir','l','j2','tz2','k','occ'])
        for run,d,occ in items:
            for (l,j2,tz),v in occ.items():
                for k,o in enumerate(v): w.writerow([run,d,l,j2,tz,k,repr(o)])
def holes(nuc):
    h={'s1/2':(0,1,0),'p3/2':(1,3,0),'p1/2':(1,1,0)}
    if nuc!='O16': h.update({'d5/2':(2,5,0),'s1/2k1':(0,1,1),'d3/2':(2,3,0)})
    return h
def nhole(nuc,tz):
    # list of (key,k) hole orbits
    return [(v[:2],v[2]) for v in holes(nuc).values()]+([((3,7),0)] if nuc=='Ca48' and tz==1 else [])
def stats(nuc,occ):
    out={}
    for tz in (-1,1):
        hk=set(nhole(nuc,tz)); npart=0
        for (l,j2,t),v in occ.items():
            if t!=tz: continue
            for k,o in enumerate(v):
                if ((l,j2),k) not in hk: npart+=(j2+1)*o
        out['Npart',tz]=npart
        for name,(l,j2,k) in holes(nuc).items(): out['dep_'+name,tz]=1-occ[(l,j2,tz)][k]
        if nuc=='Ca48' and tz==1: out['dep_f7/2',tz]=1-occ[(3,7,1)][0]
    return out
data={}; chk=[]
for key,(d,run) in runs.items():
    occ,diag=obdm(d); data[key]=(run,d,occ)
    nuc=key.split('_')[0]; Z,N=ZN[nuc]
    neg=[(o,b,k) for b,v in occ.items() for k,o in enumerate(v) if o<0]
    mn=min(neg) if neg else None
    dim=occ[(0,1,-1)].__len__(); maxl=max(b[0] for b in occ)
    chk.append(dict(run=run,rundir=d,rc=open(d+'/rc').read().strip(),dim_l0j1=dim,max_l=maxl,tr_tzm1=diag[-1],tr_tzp1=diag[1],dev_Z=diag[-1]-Z,dev_N=diag[1]-N,n_neg=len(neg),
      most_neg=mn[0] if mn else '',most_neg_block=('(l%d,j%d,tz%d,k%d)'%(mn[1][0],mn[1][1],mn[1][2],mn[2])) if mn else '',EHF=ehf(d)))
occB,diagB=obdm(B0)
chk.append(dict(run='O16_EM1820_B0_ebig10_edens10',rundir=B0,rc=open(B0+'/rc').read().strip(),dim_l0j1=len(occB[(0,1,-1)]),max_l=max(b[0] for b in occB),tr_tzm1=diagB[-1],tr_tzp1=diagB[1],dev_Z=diagB[-1]-8,dev_N=diagB[1]-8,
  n_neg=sum(1 for v in occB.values() for o in v if o<0),most_neg='',most_neg_block='',EHF=ehf(B0)))
with open(L+'/data/mp2e10_checks.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(chk[0])); w.writeheader(); w.writerows(chk)
write_occ(L+'/data/occ_mp2_e10.csv',[data[k] for k in data])
write_occ(L+'/data/occ_B0_e10.csv',[('O16_EM1820_B0_ebig10_edens10',B0,occB)])
print('STEP1')
for c in chk: print(c)
# step 3
def show(label,s):
    print(label,{k[0]+('@%d'%k[1]):round(v,5) for k,v in s.items()})
sM=stats('O16',data['O16_e10'][2]); sB=stats('O16',occB)
print('STEP3 e10')
show('MP2',sM); show('B0',sB)
print('Npart ratio', [sM['Npart',t]/sB['Npart',t] for t in (-1,1)])
mx=max(((abs(o-occB[b][k]),b,k) for b,v in data['O16_e10'][2].items() for k,o in enumerate(v)))
print('max dn',mx)
print('STEP4')
# e8 MP2
e8={}
for nuc in ('O16','Ca40','Ca48'):
    d=R+'/mp2e8/%s_EM1820_MP2_e8'%nuc; e8[nuc]=obdm(d)[0]
for lab,nuc,occ in [('O16 e8','O16',e8['O16']),('O16 e10','O16',data['O16_e10'][2]),('O16 e12','O16',data['O16_e12'][2]),
  ('Ca40 e8','Ca40',e8['Ca40']),('Ca40 e10','Ca40',data['Ca40_e10'][2]),('Ca48 e8','Ca48',e8['Ca48']),('Ca48 e10','Ca48',data['Ca48_e10'][2])]:
    show(lab,stats(nuc,occ))
