import sys,glob;sys.path.insert(0,'tools')
import numpy as np
from compare_obdm import read_obdm,top_vecs
R='/pscratch/sd/h/heinzm/nat-study/runs/Q1/'
def b0(n,i,e):
    for d in (['d8gpu','hard8gpu_O16','hard8gpu_Ca40'] if e==8 else ['d10']):
        g=glob.glob(f'{R}{d}/{n}_{i}_B0_ebig{e}_edens{e}/*OBDM.dat')
        if g:return g[0]
C=[('O16',i,8,6) for i in('EM1820','EM2020','EM2220','NNLOsat','DN2LOGO394')]+[('Ca40',i,8,6) for i in('EM1820','NNLOsat')]+[('O16','EM1820',10,8)]
for n,i,e,E in C:
    M=read_obdm(glob.glob(f"{R}{'mp2e8' if e==8 else 'mp2e10'}/{n}_{i}_MP2_e{e}/*MP2_OBDM.dat")[0]);G=read_obdm(b0(n,i,e))
    L=[];D=0
    for k in M:
        K=(E-k[0])//2+1;m,g=M[k][1],G[k][1]
        if not 0<K<len(m):continue
        w,U=top_vecs(m,K);x=top_vecs(g,K)[0]
        wm,um=np.linalg.eigh(m)
        L.append((( k[1]+1)*(x[:K].sum()-np.trace(U.T@g@U)),k,wm[0],um[:,0]@g@um[:,0],x[-1],x[K-1]))
    L.sort(reverse=True);print(n,i,'e',e,'E',E,'total',sum(a[0] for a in L))
    for a in L[:4]:print('  loss %.2e %s MP2min %.2e IMSRGocc_there %.2e IMSRGmin %.2e IMSRG_K %.2e'%a)
