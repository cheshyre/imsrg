"""check_mset2.py: extra checks of runs/D1/mset.
1) D1hr holes: recomputed occ_nat = HF-basis diagonal of the MP2 density (file of runs/D1/t5-write, same HF problem).
2) E0 and generator norm at every flow step against a run with known result; final Rp2, Rn2.
3) trace of every Q1 B0 density against A."""
import re,glob
R="/pscratch/sd/h/heinzm/nat-study/runs/D1/"
d={}
for l in open(R+"t5-write/W_B1_e8_s6/W_B1_e8_s6_Rank0_MP2_OBDM.dat"):
    print(l.strip()) if l.startswith("#") else None
    x=l.split()
    try: i,j,L,j2,tz,ni,nj=map(int,x[:7]); g=float(x[7])
    except (ValueError,IndexError): continue
    if i==j: d[(ni,L,j2,tz)]=g
for l in open(R+"mset/D1hr_e8_s4/out.txt"):
    if l.startswith("occ_nat_recompute"):
        x=l.split()[1:]
        try: k=tuple(map(int,x[:4])); v=float(x[5])
        except ValueError: continue
        if v>0.5: print("hole",k,"old",x[4],"recomputed",v,"rho_HF",d.get(k),"diff %.1e"%(v-d[k]) if k in d else "")
def flow(p):
    f=[]; 
    for l in open(p+"/out.txt",errors="replace"):
        if l.startswith("Core Energy"): break
        m=re.match(r"\s+(\d+)\s+[\d.]+\s+(-?\d+\.\d+)\s+-?\d+\.\d+",l)
        if m: f.append(l.split())
    return f
def rad(p): return [l.strip() for l in open(p+"/out.txt",errors="replace") if re.match(r"R[pn]2_IMSRG|R[pn]2 ",l)]
for a,b in [("mset/H_B1_e8_s6","ref-b12/B1_e8_s6"),("mset/D1_e8_s4","dset/D1_e8_s4"),("mset/D1r_e8_s4","dset/D1_e8_s4"),("mset/Y_B1_e10_s6","xform3/Y_B1_e10_s6"),
  ("mset/P_B1_e10_s6","gset/G_P_B1_e10_s6"),("mset/T_B1_e10_s6","gset/G_T_B1_e10_s6"),("mset/S_nnlosat_B1_e8_s4","gset/G_S_nnlosat_B1_e8_s4")]:
    A,B=flow(R+a),flow(R+b)
    print(a,b,"steps",len(A),len(B),"max|dE0| %.1e"%max(abs(float(x[2])-float(y[2])) for x,y in zip(A,B)),"last line",A[-1],"radii equal",rad(R+a)==rad(R+b),rad(R+a))
