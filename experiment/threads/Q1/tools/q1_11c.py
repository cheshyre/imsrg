#!/usr/bin/env python3
"""Q1-11-C: checks and negative eigenvalues of MP2 densities at emax 8, 10, 12. Run from anywhere.
Reuses obdm/ehf/holes/stats of occ_compare.py (exec of its function defs). Writes data/mp2e12_checks.csv and
data/mp2_negatives_by_emax.csv. Eigenvalues are read from the trailing '# l j2 tz2 occ...' lines of *_MP2_OBDM.dat."""
import os, csv, glob
L='/pscratch/sd/h/heinzm/nat-study/threads/Q1/lead/experiment/threads/Q1'
R='/pscratch/sd/h/heinzm/nat-study/runs/Q1'
exec(open(L+'/tools/occ_compare.py').read().split('data={}; chk=[]')[0].replace("L='/pscratch","L0='/pscratch"))
ZN={'O16':(8,8),'Ca40':(20,20),'Ca48':(20,28)}
def neg(occ):
    n=0; s=0.; low=(0.,None)
    for (l,j2,tz),v in occ.items():
        for k,o in enumerate(v):
            if o<0:
                n+=1; s+=(j2+1)*o
                if o<low[0]: low=(o,'(l%d,j%d,tz%d,k%d)'%(l,j2,tz,k))
    return n,s,low
def rec(run,d):
    rc=int(open(d+'/rc').read().strip()); occ,diag=obdm(d); nuc=run.split('_')[0]; Z,N=ZN[nuc]
    n,s,low=neg(occ)
    npn=sum(1 for (l,j2,tz),v in occ.items() for o in v if o<0 and tz==-1), n
    st=stats(nuc,occ)
    return dict(run=run,rundir=d,rc=rc,dim_l0j1=len(occ[(0,1,-1)]),max_l=max(k[0] for k in occ),
        tr_tzm1=diag[-1],tr_tzp1=diag[1],dev_Z=diag[-1]-Z,dev_N=diag[1]-N,n_neg=n,most_neg=low[0] if n else '',
        most_neg_block=low[1] or '',EHF=ehf(d),n_neg_p=npn[0],n_neg_n=n-npn[0],sum_neg_w=s,
        Npart_p=st['Npart',-1],Npart_n=st['Npart',1])
def find(run,e):
    g=glob.glob('%s/mp2e%d*/%s_MP2_e%d'%(R,e,run,e))+(glob.glob('%s/mp2e10/%s_MP2_e12'%(R,run)) if e==12 else [])
    g=sorted(set(g)); assert len(g)==1,(run,e,g); return g[0]
cases=['O16_EM1820','O16_EM2220','O16_NNLOsat','Ca40_EM1820','Ca40_NNLOsat']
# test vs earlier csvs
ref={}
for f in ('mp2e8_checks.csv','mp2e10_checks.csv'):
    for r in csv.DictReader(open(L+'/data/'+f)):
        ref[os.path.basename(r.get('rundir'))]=r
for run in ('O16_EM2220_MP2_e8','O16_NNLOsat_MP2_e8','Ca40_NNLOsat_MP2_e8','O16_EM1820_MP2_e8') and []: pass
out=[]; allr={}
for c in cases:
    for e in (8,10,12):
        run='%s_MP2_e%d'%(c,e)
        d=find(c,e); r=rec(run,d); r['emax']=e; r['case']=c; allr[run]=r
# reproduction test
tested=0
for r in ref.values():
    nm=os.path.basename(r['rundir'])
    if nm in allr:
        a=allr[nm]; mn=float(r['most_neg']) if r.get('most_neg') else 0.
        ok=abs((a['most_neg'] or 0.)-mn)<1e-12 and a['n_neg']==int(r['n_neg']) 
        assert ok,(nm,a['most_neg'],mn,a['n_neg'],r['n_neg']); tested+=1
# mp2e8_checks has different column set (n_neg, most_neg exist) -> compared above
print('reproduction tests passed:',tested)
cols='run,rundir,rc,dim_l0j1,max_l,tr_tzm1,tr_tzp1,dev_Z,dev_N,n_neg,most_neg,most_neg_block,EHF'.split(',')
with open(L+'/data/mp2e12_checks.csv','w',newline='') as f:
    w=csv.DictWriter(f,cols,extrasaction='ignore'); w.writeheader()
    for run,r in allr.items():
        if r['emax']==12: w.writerow(r)
c2='case,emax,run,rundir,rc,n_neg_total,n_neg_p,n_neg_n,sum_neg_w2j1,most_neg,most_neg_block,Npart_p,Npart_n,dev_Z,dev_N,EHF'.split(',')
with open(L+'/data/mp2_negatives_by_emax.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(c2)
    for r in allr.values():
        w.writerow([r['case'],r['emax'],r['run'],r['rundir'],r['rc'],r['n_neg'],r['n_neg_p'],r['n_neg_n'],r['sum_neg_w'],r['most_neg'],r['most_neg_block'],r['Npart_p'],r['Npart_n'],r['dev_Z'],r['dev_N'],r['EHF']])
for r in allr.values(): print(r['case'],r['emax'],r['rc'],r['n_neg'],r['n_neg_p'],r['n_neg_n'],'%.3e'%r['sum_neg_w'],r['most_neg'],r['most_neg_block'],'%.4f %.4f'%(r['Npart_p'],r['Npart_n']),'%.1e %.1e'%(r['dev_Z'],r['dev_N']),r['EHF'])
