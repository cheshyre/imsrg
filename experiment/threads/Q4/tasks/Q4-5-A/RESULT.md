Done: the 20-run set b3h2 passed all checks and was submitted as 5 jobs (63382180-63382185), all pending.

Task Q4-5-A. Done check: pass (nat.py jobs --thread Q4 lists nat-Q4-b3h2-000..004 PENDING, 2.5 h each).

| What | Value | Kind | Source file |
|---|---|---|---|
| EHF | -104.7160805 (matches INPUTS.md) | measured | /pscratch/sd/h/heinzm/nat-study/builds/e0f6d48/CHECK |
| Core Energy | -142.649636 (matches INPUTS.md) | measured | same |
| NAT_frozen parsed | imsrg++.cc line 144 `parameters.s("NAT_frozen")`, used at lines 617, 633 (hf.SetFrozenNAT) in e0f6d48 | measured | D1 repo, git show e0f6d48:src/imsrg++.cc |
| 15 B3 lines vs same-name-B2 args.txt | only difference: NAT_frozen=true instead of use_HF_reference_in_NAT=true (plus per-run flowfile/intfile names, absent from the run set); emax_imsrg equal to the B2 run | measured | /pscratch/sd/h/heinzm/nat-study/runs/Q4/*/<B2 name>/args.txt |
| 5 _gs lines vs base args.txt | arguments identical (only flowfile/intfile name tokens differ, absent from the run set) | measured | same |

Jobs submitted: 63382180 (b3h2-000), 63382181 (-001), 63382182 (-002), 63382184 (-003), 63382185 (-004); run dir /pscratch/sd/h/heinzm/nat-study/runs/Q4/b3h2.
Files written: /pscratch/sd/h/heinzm/nat-study/threads/Q4/lead/experiment/threads/Q4/tasks/Q4-5-A/RESULT.md. Run set unchanged.

Not done or not verified: run outputs (jobs not yet run).

Notes: the args.txt comparison treated flowfile/intfile as name-specific tokens, which differ by run name by construction.

Next: when the jobs finish, check HybridRemovedNorm prints and compare _gs vs the baseline runs of the same name.
