# Task Q3-21-E: Submit 40Ca NNLOsat IMSRG(3)-N7 at (4,9), e_big 10, B1/B4/B2/B5/B3, e_small 6 and 8

Do this now: open T/tools/gen_nnlo.py (functions basis, n7, i2; constants COMMON, DD, DF, W).

Thread Q3, cycle 21, task 5 of 5 in this cycle. Time: about 20 minutes of your work. Node-hours: at most 48 (one node, chain.py 4x32, 48:00:00); the director's limit is 60.
Below, T = /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/threads/Q3 and R = /pscratch/sd/h/heinzm/nat-study/runs/Q3; write them out in full in commands and files.
(t,E) means emax_3body_imsrg, e3max_imsrg. Purpose: director's directive Q3.4, second nucleus. No N7 cost for 40Ca has been measured; chain.py cuts runs at the time limit (rc 124), so the order of the list sets what is measured first.

## Steps

1. Write T/tools/gen_ca_nnlo.py, importing from gen_nnlo.py (do not change it). Take COMMON and replace reference=O16 by reference=Ca40 and valence_space=O16 by valence_space=Ca40 (each must occur exactly once; otherwise stop). Density: /pscratch/sd/h/heinzm/nat-study/products/Q1/densities/Ca40_NNLOsat_B0_ebig10_edens10/ and the *_OBDM.dat file in it (exactly one; otherwise stop), with NAT_density_basis=HF, as gen_nnlo.basis does for B4/B5. Bases B1x10, B4x10, B2x10, B5x10, B3x10 with the same basis keys as gen_nnlo.basis (emax=10). Ids: i2-Ca40sat-B?x10-e{6,8}, n7-Ca40sat-B?x10-e{6,8}-t4-E9.
2. Order in T/runsets/q3-ca-nnlo.runs (20 lines): the 10 i2 lines (e6 first, bases in the order above), then the 5 N7 lines at e6, then the 5 N7 lines at e8.
3. The script checks and prints PASS or FAIL: 20 lines; ids distinct and new in T/runsets; every line has reference=Ca40, valence_space=Ca40, emax=10, eta_criterion=1e-3, ds_0=0.01, the NNLOsat 2bme and 3bme paths, and no O16; density keys only in B4/B5, NAT_frozen=true only in B3, use_HF_reference_in_NAT=true only in B2/B5; N7 lines have emax_3body_imsrg=4 e3max_imsrg=9 imsrg3_n7=true scratch=AUTO; no omega_norm_max; the density input.txt has the same 2bme and 3bme; all paths exist.
4. If all pass: `mkdir /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-ca-nnlo`, `export OMP_STACKSIZE=1G`, `python3 T/tools/chain.py T/runsets/q3-ca-nnlo.runs /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-ca-nnlo 48:00:00`, `python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py submit --thread Q3 --name q3-ca-nnlo --time 48:00:00 /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-ca-nnlo/chain.sh`.

## Done when

`python3 /pscratch/sd/h/heinzm/nat-study/main/tools/nat/nat.py jobs --thread Q3` lists q3-ca-nnlo, and its chain.list has 20 lines.

## Write

T/tools/gen_ca_nnlo.py, the run file, the run directory, and T/tasks/Q3-21-E/RESULT.md (with the job id) in the form of /pscratch/sd/h/heinzm/nat-study/threads/Q3/lead/experiment/framework/templates/RESULT.md. Nothing else. Do not commit.

## If something is off

- A check fails, or nat.py refuses -> submit nothing, write the reason into RESULT.md.
- Anything unexpected: one line under "Notes" in RESULT.md and stop. Do not investigate it.
