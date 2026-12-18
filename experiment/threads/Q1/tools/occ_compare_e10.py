#!/usr/bin/env python3
"""Q1-7-C: MP2 vs IMSRG(2) at e10 for Ca40/Ca48, O16 hardness series at e10. Imports helpers from occ_compare via exec of its function defs."""
import os,re,csv,sys
L='/pscratch/sd/h/heinzm/nat-study/threads/Q1/lead/experiment/threads/Q1'
R='/pscratch/sd/h/heinzm/nat-study/runs/Q1'
src=open(L+'/tools/occ_compare.py').read().split('data={}; chk=[]')[0]
exec(src)
rows=[]; newocc=[]
e8=list(csv.DictReader(open(L+'/data/mp2_vs_imsrg_occ_e8.csv')))
e8={r['pair']:r for r in e8}
names={'s1/2':'s1/2','p3/2':'p3/2','p1/2':'p1/2','d5/2':'d5/2','s1/2k1':'s1/2k1','d3/2':'d3/2'}
for nuc in ('Ca40','Ca48'):
    dM=R+'/mp2e10/%s_EM1820_MP2_e10'%nuc; dB=R+'/d10/%s_EM1820_B0_ebig10_edens10'%nuc
    assert open(dM+'/rc').read().strip()=='0' and open(dB+'/rc').read().strip()=='0'
    eM,eB=float(ehf(dM)),float(ehf(dB)); print(nuc,'EHF',eM,eB,'diff',eM-eB)
    if abs(eM-eB)>1e-6: print('EHF MISMATCH, skip'); continue
    oM,_=obdm(dM); oB,_=obdm(dB)
    newocc.append((os.path.basename(dB),dB,oB))
    sM,sB=stats(nuc,oM),stats(nuc,oB)
    mx=max(((abs(o-oB[b][k]),b,k) for b,v in oM.items() for k,o in enumerate(v)))
    row={'pair':nuc+'_EM1820','emax':10,'EHF_MP2':eM,'EHF_IMSRG2':eB}
    for tz in (-1,1):
        for n in holes(nuc):
            row['dep_%s_tz%+d_MP2'%(n,tz)]=sM['dep_'+n,tz]; row['dep_%s_tz%+d_IMSRG2'%(n,tz)]=sB['dep_'+n,tz]
        if nuc=='Ca48' and tz==1:
            row['dep_f7/2_tz+1_MP2']=sM['dep_f7/2',1]; row['dep_f7/2_tz+1_IMSRG2']=sB['dep_f7/2',1]
        row['Npart_tz%+d_MP2'%tz]=sM['Npart',tz]; row['Npart_tz%+d_IMSRG2'%tz]=sB['Npart',tz]; row['Npart_tz%+d_ratio'%tz]=sM['Npart',tz]/sB['Npart',tz]
    row['max_abs_dn']=mx[0]; row['max_dn_block']='(l%d,j%d,tz%d,k%d)'%(mx[1][0],mx[1][1],mx[1][2],mx[2])
    rows.append(row)
    e=e8[nuc+'_EM1820']
    print(nuc,'e10 vs e8')
    for tz in (-1,1):
        for n in holes(nuc):
            print(' dep',n,tz,'MP2 %.5f (e8 %.5f) IMSRG2 %.5f (e8 %.5f)'%(sM['dep_'+n,tz],float(e['dep_%s_tz%+d_MP2'%(n,tz)]),sB['dep_'+n,tz],float(e['dep_%s_tz%+d_IMSRG2'%(n,tz)])))
        if nuc=='Ca48' and tz==1: print(' dep f7/2 MP2 %.5f (e8 %.5f) IMSRG2 %.5f (e8 %.5f)'%(sM['dep_f7/2',1],float(e['dep_f7/2_tz+1_MP2']),sB['dep_f7/2',1],float(e['dep_f7/2_tz+1_IMSRG2'])))
        print(' Npart',tz,'MP2 %.5f (e8 %.5f) IMSRG2 %.5f (e8 %.5f) ratio %.4f (e8 %.4f)'%(sM['Npart',tz],float(e['Npart_tz%+d_MP2'%tz]),sB['Npart',tz],float(e['Npart_tz%+d_IMSRG2'%tz]),sM['Npart',tz]/sB['Npart',tz],float(e['Npart_tz%+d_ratio'%tz])))
    print(' maxdn',mx,'e8',e['max_abs_dn'],e['max_dn_block'])
# hardness
occ8={}
for r in csv.DictReader(open(L+'/data/occ_B0_e8.csv')):
    occ8.setdefault(r['run'],{}).setdefault((int(r['l']),int(r['j2']),int(r['tz2'])),[]).append(float(r['occ']))
print('HARD')
for it in ('EM1820','EM2020','EM2220','NNLOsat','DN2LOGO394'):
    d=R+'/hard10gpu/O16_%s_B0_ebig10_edens10'%it
    assert open(d+'/rc').read().strip()=='0'
    o,dg=obdm(d); s=stats('O16',o); s8=stats('O16',occ8['O16_%s_B0_ebig8_edens8'%it])
    newocc.append((os.path.basename(d),d,o))
    print(it,'EHF',ehf(d),'trdev',dg[-1]-8,dg[1]-8,'neg',sum(1 for v in o.values() for x in v if x<0))
    for tz in (-1,1): print('  tz',tz,'p3/2 dep e10 %.5f e8 %.5f | Npart e10 %.5f e8 %.5f'%(s['dep_p3/2',tz],s8['dep_p3/2',tz],s['Npart',tz],s8['Npart',tz]))
    row={'pair':'O16_%s'%it,'emax':10,'EHF_IMSRG2':ehf(d)}
    for tz in (-1,1):
        for n in holes('O16'): row['dep_%s_tz%+d_IMSRG2'%(n,tz)]=s['dep_'+n,tz]; row['dep_%s_tz%+d_IMSRG2_e8'%(n,tz)]=s8['dep_'+n,tz]
        row['Npart_tz%+d_IMSRG2'%tz]=s['Npart',tz]; row['Npart_tz%+d_IMSRG2_e8'%tz]=s8['Npart',tz]
    rows.append(row)
keys=[]
for r in rows:
    for k in r:
        if k not in keys: keys.append(k)
with open(L+'/data/mp2_vs_imsrg_occ_e10.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=keys,restval=''); w.writeheader(); w.writerows(rows)
# append eigenvalues (skip runs already present)
have={r['rundir'] for r in csv.DictReader(open(L+'/data/occ_B0_e10.csv'))}
with open(L+'/data/occ_B0_e10.csv','a',newline='') as fh:
    w=csv.writer(fh)
    for run,d,occ in newocc:
        if d in have: continue
        for (l,j2,tz),v in occ.items():
            for k,x in enumerate(v): w.writerow([run,d,l,j2,tz,k,repr(x)])
