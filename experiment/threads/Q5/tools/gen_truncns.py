#!/usr/bin/env python3
"""Set truncns: control for F-Q5-006 without splitting of Omega (omega_norm_max=50000, as runs/Q2/ns10), where the
equal-space offset between hybrid bases is below 1 keV. EM1.8/2.0, 16O and 40Ca, e_big 14, e_small 8 and 10:
B2 (MP2), B5 from HF densities at e_dens 10 and 12, T5 from the B2 14 -> 10 density. Submits nothing."""
import os
W = "/pscratch/sd/h/heinzm/nat-study"; T = W + "/runs/Q5/truncns"; CB = W + "/builds/43f9269/libsci-zen3/imsrg++"
names = []
for es in (8, 10):
    for n, p in (("o16", "p14o"), ("ca40", "p14ca")):
        src = {"B2": f"{W}/runs/Q4/h1nat/em1820_{n}_B2_eb14_es{es}",
               "B5_ed10": f"{W}/runs/Q4/b45/em1820_{n}_B5h_d10_eb14_es8" if es == 8 else f"{W}/runs/Q2/{p}/em1820_{n}_B5_eb14_ed10_es10",
               "B5_ed12": f"{W}/runs/Q2/{p}/em1820_{n}_B5_eb14_ed12_es{es}",
               "T5_tb10": f"{W}/runs/Q5/trunc/em1820_{n}_B5_eb14_tb10_es8"}
        for v, d in src.items():
            i = f"em1820_{n}_{v}_eb14_es{es}_ns"; names.append(i)
            new = {"emax_imsrg": es, "omega_norm_max": 50000, "intfile": i, "flowfile": i + ".flow"}
            a = [w for w in open(d + "/args.txt").read().split() if w.split("=")[0] not in new]
            for w in a:
                if w.startswith(("NAT_density_file=", "NAT_density_transform=")): assert os.path.getsize(w.split("=", 1)[1]) > 0
            if os.path.exists(f"{T}/{i}/rc"): continue
            os.makedirs(f"{T}/{i}", exist_ok=True)
            open(f"{T}/{i}/args.txt", "w").write(" ".join(a + [f"{k}={x}" for k, x in new.items()]) + "\n")
open(T + "/all.sh", "w").write(f"""#!/bin/bash
# set truncns, {len(names)} runs, 4 at a time with 32 threads, build 43f9269 (tools/gen_truncns.py)
export OMP_NUM_THREADS=32 OPENBLAS_NUM_THREADS=1 OMP_PROC_BIND=false OMP_STACKSIZE=1G
export T={T} B={CB}
grep -q "EHF = -104.7160805" {W}/builds/43f9269/CHECK && grep -q "Core Energy = -142.649636" {W}/builds/43f9269/CHECK || {{ echo "build check failed"; exit 1; }}
one() {{
  cd $T/$1 || return 0
  [ "$(cat rc 2>/dev/null)" = 0 ] && return 0
  echo "start $(date -u +%FT%TZ) $(hostname) job $SLURM_JOB_ID" > run.info
  /usr/bin/time -v -o time.txt $B $(cat args.txt) > out.txt 2>&1; echo $? > rc
  echo "end $(date -u +%FT%TZ)" >> run.info
}}
export -f one
printf '%s\\n' {" ".join(names)} | xargs -P 4 -I{{}} bash -c 'one {{}}'
""")
print(len(names))
