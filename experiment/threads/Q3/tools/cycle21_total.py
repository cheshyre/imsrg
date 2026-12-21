import csv
D='/pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3/data/'
SP=[(4,12),(4,9),(6,9),(6,12)]
def ld(f): return list(csv.DictReader(open(D+f)))
def tab(rows,bases,bn,spaces,es,name):
    # rows: dict (basis,e,t,E)->(EN7,E2,dE,dirN7,dir2)
    out=[]
    for (t,E) in spaces:
        for e in es:
            for b in bases:
                k=(bn(b),e,t,E)
                if k in rows: out.append(dict(kind='value',space=f'({t},{E})',e_small=e,basis=b,E_IMSRG2=rows[k][1],E_N7=rows[k][0],dE_N7=rows[k][2],run_dir_N7=rows[k][3],run_dir_IMSRG2=rows[k][4]))
    return out
def diffs(vals,pairs,bases):
    v={(r['space'],r['e_small'],r['basis']):r for r in vals}
    out=[];sp=sorted(set((r['space'],r['e_small']) for r in vals))
    for s,e in sp:
        for a,b in pairs:
            if (s,e,a) in v and (s,e,b) in v:
                A,B=v[(s,e,a)],v[(s,e,b)]
                out.append(dict(kind=f'diff {a}-{b}',space=s,e_small=e,basis=f'{a}-{b}',E_IMSRG2=round(float(A['E_IMSRG2'])-float(B['E_IMSRG2']),6),E_N7=round(float(A['E_N7'])-float(B['E_N7']),6),dE_N7=round(float(A['dE_N7'])-float(B['dE_N7']),6),run_dir_N7=A['run_dir_N7']+' ; '+B['run_dir_N7'],run_dir_IMSRG2=A['run_dir_IMSRG2']+' ; '+B['run_dir_IMSRG2']))
    # steps
    for s in sorted(set(r['space'] for r in vals)):
        for b in bases:
            for e0,e1 in [(4,6),(6,8)]:
                if (s,e0,b) in v and (s,e1,b) in v:
                    A,B=v[(s,e0,b)],v[(s,e1,b)]
                    out.append(dict(kind=f'step e{e0}->e{e1}',space=s,e_small=f'{e0}->{e1}',basis=b,E_IMSRG2=round(float(B['E_IMSRG2'])-float(A['E_IMSRG2']),6),E_N7=round(float(B['E_N7'])-float(A['E_N7']),6),dE_N7=round(float(B['dE_N7'])-float(A['dE_N7']),6),run_dir_N7=A['run_dir_N7']+' ; '+B['run_dir_N7'],run_dir_IMSRG2=A['run_dir_IMSRG2']+' ; '+B['run_dir_IMSRG2']))
    return out
def write(f,rows):
    F=['kind','space','e_small','basis','E_IMSRG2','E_N7','dE_N7','run_dir_N7','run_dir_IMSRG2']
    w=csv.DictWriter(open(D+f,'w'),F);w.writeheader();w.writerows(rows)
# NNLO
r=ld('nnlo_dE_cycle21.csv'); R={}
for x in r:
    if x['scheme']!='default': continue
    R[(x['basis'],int(x['e_small']),int(x['t']),int(x['E']))]=(x['E_N7'],x['E_IMSRG2'],x['dE_N7'],x['run_dir_N7'],x['run_dir_IMSRG2'])
B=['B1','B4','B2','B5','B3']
v=tab(R,B,lambda b:b,SP,[4,6,8],'nnlo')
write('total_nnlo_cycle21.csv',v+diffs(v,[('B4','B1'),('B5','B2'),('B3','B5')],B))
# EM
r=ld('n7_correction_cycle20.csv'); R={}
for x in r: R[(x['basis'],int(x['e_small']),int(x['emax_3body_imsrg']),int(x['e3max_imsrg']))]=(x['E_N7'],x['E_IMSRG2'],x['dE_N7'],x['run_dir_N7'],x['run_dir_IMSRG2'])
out=[]
for eb,bs in [(10,['B1x10','B4x10','B2x10','B5x10']),(14,['B1','B4x14','B2','B5x14'])]:
    alias={b:f'B{b[1]}' for b in bs}  # logical label B1,B4,B2,B5
    v=tab(R,bs,lambda b:b,SP,[4,6,8],'em')
    for x in v: x['basis']=alias[x['basis']]
    L=['B1','B4','B2','B5']
    d=diffs(v,[('B4','B1'),('B5','B2')],L)
    for x in v+d: x['kind']=f'ebig{eb} '+x['kind']; out.append(x)
write('total_em_cycle21.csv',out)
print(len(out))
