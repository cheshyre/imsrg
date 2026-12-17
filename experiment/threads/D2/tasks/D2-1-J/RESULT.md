count3b.py now reproduces the code's no-cut three-body count for mn-e3-n7 (13223) and for every ref-mn run's "out of" total (2099, 13223, 58246), with `--selftest` still PASS.

Done check: passed. Script mode: `python3 tools/count3b.py --emax E --emax3b E --e3max 12` (defaults: `--pauli`, `--jcap doc`); the "kets" field of the COUNT line is the code-comparable number.

Key finding on settings (read from src): E3max default is the parameter e3max=12 (Parameters.hh:149), emax_3body = emax by default. The printed count is taken in the HF model space (emax, emax_3body=emax, E3max=12), not in the `*_imsrg` space (ModelSpace constructor, ModelSpace.cc:151; imsrg++.cc:358). The earlier 13468 used emax3b=3, e3max=9 and no Pauli rules; 13223 is (3,3,12) with the rules R5-R8 of CheckChannel_ket (ThreeBodyChannel.cc:53-70), now listed in the script header. Without the rules the same space gives 13469 with the full J cap (13468 with the doc cap).

| run dir (ref-mn/) | args emax / emax_3body_imsrg / e3max_imsrg | code total (measured, out.txt) | script total (derived) | equal |
|---|---|---|---|---|
| mn-e2-n7 | 2 / - / - | 2099 | 2099 | yes |
| mn-e2-n7-e3b1-E3 | 2 / 1 / 3 | 2099 | 2099 (emax=2, 3b=2, E3max=12) | yes |
| mn-e3-n7 | 3 / - / - | 13223 | 13223 | yes |
| mn-e3-n7-e3b2-E6 | 3 / 2 / 6 | 13223 | 13223 (HF space) | yes |
| mn-e3-n7-dE2 | 3 / - / - | 13223 | 13223 | yes |
| mn-e3-n7-dE4 | 3 / - / - | 13223 | 13223 | yes |
| mn-e4-n7 e3b2-E6 | 4 / 2 / 6 | 58246 | 58246 (emax=4, 3b=4, E3max=12) | yes |
| mn-e4-n7-e3b4-E8 | 4 / 4 / 8 | 58246 | 58246 | yes |
| mn-nat3-n7, -occ1, -occ1e-4, -occ1e-6 | 3 / - / - | 13223 | 13223 | yes |

(All sources: /pscratch/sd/h/heinzm/nat-study/runs/D2/ref-mn/<dir>/out.txt and args.txt; the run dir for the e4 e3b2 row is mn-e4-n7-e3b2-E6. The -im2 runs have no count line.)

Not reproduced: the "kept" numbers under cuts. dE3max=2: code 1474, script `--metric dE --eps 2` 1849; dE3max=4: code 11178, script 8389. The script's e_F/dE definition does not match the code's `e_fermi` (not followed up). The OccNat3Cut kept counts (0, 762, 12714) were not tried (need the natural-orbital occupations).

Jobs submitted: none. Files written: tools/count3b.py, this file. Not committed.

Notes: the -im2 run dirs have no count line; the flow runs in the *_imsrg model space, whose own count is not printed.
