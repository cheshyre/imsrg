import csv
R={(r['set'],r['run_id']):float(r['E_final']) for r in csv.DictReader(open('data/runs_cycle12.csv')) if r['E_final'] and r['rc']=='0'}
out=open('data/splitting_cycle12.csv','w'); w=csv.writer(out,lineterminator='\n')
w.writerow('basis,omega_norm_max,E_IMSRG2_e6,E_N7_4_8,E_N7_4_12,dE_4_8,dE_4_12,step,note'.split(','))
D={}
for b in('B2x8','B5x8'):
    for sc,nm in(('0.25',''),('0.125','w0125-'),('none','wns-')):
        if nm: i2=R['q3-spl-i2',nm+'i2-O16-%s-e6'%b]; a=R['q3-spl-n7',nm+'n7-O16-%s-e6-t4-E8'%b]; c=R.get(('q3-spl-n7',nm+'n7-O16-%s-e6-t4-E12'%b))
        else: i2=R['q3-l3p-s','tri-O16-%s-e6'%b]; a=R['q3-l3p-s','n7-O16-%s-e6-t4-E8'%b]; c=R['q3-l3p2-m','n7-O16-%s-e6-t4-E12'%b]
        nc=''
        if c is None: c={'B2x8':-126.647367,'B5x8':-126.668904}[b]; nc='(4 12) run cut at 4 h: s=14.3: not converged'
        D[b,sc]=(a-i2,c-i2,c-a); row=[b,sc,i2,a,c]+['%.6f'%x for x in D[b,sc]]+[nc]; w.writerow(row); print(*row)
for sc in('0.25','0.125','none'): print(sc,'B5-B2:',['%.4f'%(D['B5x8',sc][k]-D['B2x8',sc][k]) for k in range(3)],'ratio step %.3f'%(D['B5x8',sc][2]/D['B2x8',sc][2]))
T={(r['basis'],int(r['e_small']),int(r['emax_3body_imsrg']),int(r['e3max_imsrg'])):float(r['dE_N7']) for r in csv.DictReader(open('data/n7_correction_cycle12.csv'))}
t=lambda b,e,x:T[(b,e)+x]
for b in('B1x8','B4x8','B2x8','B5x8'): print(b,['%.4f'%(t(b,6,y)-t(b,6,x)) for x,y in(((4,8),(4,9)),((4,9),(4,10)),((4,9),(4,12)),((4,9),(6,9)))])
for b in('B0','B2'):
  for e in(6,8): print(b,e,['%.4f'%(t(b,e,y)-t(b,e,x)) for x,y in(((4,9),(4,12)),((4,9),(6,9)),((4,12),(6,12)),((6,9),(6,12)))])
for b in('B0','B2'): print(b,'(6,12) e6->e8 %.4f'%(t(b,8,(6,12))-t(b,6,(6,12))))
for b in('B1x8','B1x10','B2x8','B2x10','B2'): print(b,'(4,12) e4->e6 %.4f'%(t(b,6,(4,12))-t(b,4,(4,12))))
