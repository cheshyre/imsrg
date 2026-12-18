# D2-8-AI result

Set e3proj (8 runs) is submitted as job 63391318, and the index check found 0 violations in 440 kept triples (not yet run, so no physics result).

## Numbers
- Index check (measured, tools/make_e3lists.py, dE rule eF=1.5, eps=2 from count3b): runs/D2/chk2/s-e3-dE2/kept.txt 220 triples, 0 violations; runs/D2/chk2/s-e4-e3b2-dE2/kept.txt 220 triples, 0 violations.
- List sizes (measured, data/lists/): e3_E6.txt 892 triples, e3_b2.txt 364, e4_b2.txt 364.
- Native partners confirmed in data/lowE3f-runs.txt (measured): l-e3-none and l-nat3-none have emax=3 emax_3body_imsrg=3 e3max_imsrg=6 threebody_cut=none (l-nat3-none with basis=NAT). No substitution needed.
- Submission (measured): `nat.py bundle` gave job 63391318, run dir /pscratch/sd/h/heinzm/nat-study/runs/D2/e3proj; `nat.py runs --thread D2 --name e3proj` lists 8 runs, all pending.

## Files
tools/make_e3lists.py, data/lists/{e3_E6,e3_b2,e4_b2}.txt, data/e3proj-runs.txt (all under experiment/threads/D2). Not committed.

## Notes
- e3_b2.txt and e4_b2.txt are identical in content (orbit indices are a prefix of the same order); both kept as separate files as the card asked.
