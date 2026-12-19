"""Writes tset.sh: densities above the old 1e-8 trace limit, read at e_big > e_dens with build 43f9269.
Known answer: pure natural orbitals from an embedded density span the same space, so E0(e_big) = E0(e_big = e_dens)."""
import csv,os
R="/pscratch/sd/h/heinzm/nat-study/"; RD=R+"runs/D1/tset/"; H=R+"threads/D1/lead/experiment/threads/D1/"
pairs={os.path.basename(r["density"]).replace("_Rank0_OBDM.dat",""):r for r in csv.DictReader(open(H+"data/transform_pairs.csv"))}
def args(run): return [x for x in open(R+"runs/D1/mset/"+run+"/args.txt").read().split() if x.split("=")[0] not in
  ("emax","emax_imsrg","intfile","flowfile","A","reference","valence_space","NAT_density_file","NAT_density_basis","NAT_density_transform","NAT_density_emax","NAT_occ_imsrg","NAT_occ_recompute")]
em,ns=args("T_B1_e10_s6"),args("S_nnlosat_B1_e8_s4")
O="A=16 reference=O16 valence_space=O16".split(); C="A=40 reference=Ca40 valence_space=Ca40".split()
runs=[("T_B1_e12_s6",em+O,"O16_EM1820_B0_ebig10_edens10",10,12,20),
("N_B1_e8_s6",ns+O,"O16_NNLOsat_B0_ebig8_edens8",8,8,8),("N_B1_e10_s6",ns+O,"O16_NNLOsat_B0_ebig8_edens8",8,10,8),
("C_B1_e10_s6",ns+C,"Ca40_NNLOsat_B0_ebig10_edens10",10,10,8),("C_B1_e12_s6",ns+C,"Ca40_NNLOsat_B0_ebig10_edens10",10,12,20)]
s="#!/bin/bash\nexport OMP_STACKSIZE=1G\necho \"OMP_STACKSIZE $OMP_STACKSIZE ulimit-s $(ulimit -s) $(hostname) ${SLURM_JOB_ID:-none} $(date -u +%FT%TZ)\"\n"
for n,a,d,ed,eb,th in runs:
    p=pairs[d]; assert p["verdict"]=="ok" and os.path.exists(p["density"]) and os.path.exists(p["matrix"])
    a=a+["emax=%d"%eb,"emax_imsrg=6","NAT_density_file="+p["density"]]
    a+=["NAT_density_basis=HF"] if eb==ed else ["NAT_density_basis=transform","NAT_density_transform="+p["matrix"],"NAT_density_emax=%d"%ed]
    a=" ".join(a+["intfile="+n,"flowfile="+n+".flow"])
    s+="( mkdir -p {d}; cd {d}; [ \"$(cat rc 2>/dev/null)\" = 0 ] && exit 0; echo '{a}' > args.txt; OMP_NUM_THREADS={t} OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false timeout 6000 /usr/bin/time -v -o time.txt {b} {a} > out.txt 2>&1; echo $? > rc ) &\n".format(d=RD+n,a=a,t=th,b=R+"builds/43f9269/libsci-zen3/imsrg++")
s+="wait\n"
g="python3 "+H+"tools/gate.py "+RD
s+="e0() { grep -oP '(?<=E0 = )\\S+' <<< \"$1\"; }\nbad=0\n"
s+="o=$(%sT_B1_e12_s6 -126.599005814) || bad=1; echo \"T12 $o\"\n"%g
for x,a,b in (("N","e8","e10"),("C","e10","e12")):
    s+="o=$({g}{x}_B1_{a}_s6) || bad=1; echo \"{x} {a} $o\"; o=$({g}{x}_B1_{b}_s6 $(e0 \"$o\")) || bad=1; echo \"{x} {b} $o\"\n".format(g=g,x=x,a=a,b=b)
s+="exit $bad\n"
open(H+"tasks/D1-12-A/tset.sh","w").write(s)
