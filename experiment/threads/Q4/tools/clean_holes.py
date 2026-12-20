"""Offline test of F-Q4-020: rebuild the frozen orbitals from the e_dens 10 densities, as in the runs and with the e 10 holes projected out first.
Written by the nat-checker of cycle 15, taken over by the lead. Usage: python3 tools/clean_holes.py > data/clean_holes.md"""
import sys,numpy as np,re,collections
import os; T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'kept_orbitals.py')
src=open(T).read().split("for nuc in (")[0]
exec(compile(src.replace("__file__","T"),T,"exec"))
def arma(f):
    b=open(f,'rb').read(); h=b.split(b'\n',2); r,c=map(int,h[1].split())
    return np.frombuffer(h[2],float,r*c).reshape(c,r).T
R='/pscratch/sd/h/heinzm/nat-study/runs/Q1/mp2e10/'; P='/pscratch/sd/h/heinzm/nat-study/products/Q1/densities/'
for nuc,A in(('O16',16),('Ca40',40),('Ca48',48)):
  C=arma(f'{R}{nuc}_EM1820_MP2_e10/{nuc}_EM1820_MP2_e10_Rank0_C_HO2HF.mat')
  ref=load(D[nuc,'B3'])
  for dens,fb,f in(('MP2','B3d',f'{R}{nuc}_EM1820_MP2_e10/{nuc}_EM1820_MP2_e10_Rank0_MP2_OBDM.dat'),('IM2','B5f',f'{P}{nuc}_EM1820_B0_ebig10_edens10/{nuc}_EM1820_B0_ebig10_edens10_Rank0_OBDM.dat')):
    ch=collections.defaultdict(dict); idx=collections.defaultdict(dict)
    for l in open(f):
        if l[0]=='#':continue
        w=l.split()
        if len(w)<8: continue
        i,j,L,j2,t,ni,nj=map(int,w[:7]); g=float(w[7]); c=(L,j2,t)
        ch[c][ni,nj]=ch[c][nj,ni]=g; idx[c][ni]=i; idx[c][nj]=j
    run=load(D[nuc,fb]) if (nuc,fb) in D else None
    tot=collections.Counter(); out=[]
    for c in ref:
        L,j2,t=c; N=len(ref[c]); 
        nh=sum(ref[c][n][0]>.5 for n in ref[c])
        rho=np.zeros((N,N)); m=len(idx[c]); h10=np.zeros((N,nh))
        if m:
            ii=[idx[c][n] for n in range(m)]; U=C[np.ix_(ii,ii)]
            g=np.array([[ch[c].get((a,b),0) for b in range(m)] for a in range(m)])
            rho[:m,:m]=U@g@U.T; h10[:m,:]=U[:,:nh]
        H=np.array([ref[c][n][2] for n in range(nh)]).T.reshape(N,nh)
        P14=np.eye(N)-H@np.linalg.pinv(H) if nh else np.eye(N)
        P10=np.eye(N)-h10@h10.T
        K=[n for n in range(N) if 2*n+L<=8]; kp=len([n for n in K if n>=nh])
        if not K: continue
        def basis(r):
            e,v=np.linalg.eigh(P14@r@P14); o=np.argsort(-e); return e[o],v[:,o]
        def lost(v):
            Q=np.hstack([H,v[:,:kp]]); 
            return sum((j2+1)*ref[c][n][1]*(1-np.sum((np.linalg.pinv(Q)@ref[c][n][2])*(Q.T@ref[c][n][2]))) for n in K if n>=nh)
        e1,v1=basis(rho); e2,v2=basis(P10@rho@P10)
        tot['frozen e14 hole']+=lost(v1); tot['e10 hole removed first']+=lost(v2)
        if nh:
            e=[run[c][n][1] for n in K if n>=nh] if run else []
            out.append((c,'1-|<h10|h14>|^2',round(nh-np.sum((H.T@h10)**2),6),'tail h14',round(np.sum(H[m:]**2),6),'run occ',e,'mine',e1[:kp].round(5).tolist(),'clean',e2[:kp].round(5).tolist(),'lost',round(lost(v1),5),round(lost(v2),5)))
    print(nuc,dens,{k:round(v,5) for k,v in tot.items()})
    for o in out: print('   ',*o)
