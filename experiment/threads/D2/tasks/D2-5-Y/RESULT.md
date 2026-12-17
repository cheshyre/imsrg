# Result D2-5-Y

count3b's dE rule now reproduces the code's kept lists exactly: 0 differing triples in all three dE runs of runs/D2/part (220/220, 1320/1320, 220/220) (measured).

## The code's rule (read-only, /pscratch/sd/h/heinzm/nat-study/threads/D2/agents/proj)
- Builder: src/ThreeBodyCut.cc:20-70 BuildKeptTriples, dE branch at :61-65: keep if sum over p,q,r of |(2n+l) - ef[tz2]| <= eps; orbits from orbits_3body_space_ (e<=emax_3body), p<=q<=r, e_p+e_q+e_r <= ms.GetE3max().
- ef = ms.GetEFermi(), from ModelSpace::FindEFermi (src/ModelSpace.cc:1224-1260): highest hole e per tz, and if that orbit is full (occ>0.99) ef = 0.5*(e_hole_max + e_particle_min). For O16: ef = 1.5 for both tz. The old count3b used ef = 1 (hole max, no half-way shift); that was the whole difference.
- Called at src/imsrg++.cc:960 (threebody_cut=dE, eps = threebody_cut_eps).

## Change
tools/count3b.py: new parameter dE_rule (default "code", CLI --dE-rule code|old); "old" keeps the previous rule. Other rules unchanged; --selftest PASS.

## Numbers (data/count3b-dE.csv, measured, triples compared one by one against each run's kept.txt)
| run | eps | count3b | code | differing |
|---|---|---|---|---|
| p-e3-dE2 | 2 | 220 | 220 | 0 |
| p-e3-dE4 | 4 | 1320 | 1320 | 0 |
| p-e4-e3b2-dE2 | 2 | 220 | 220 | 0 |
Run directories: /pscratch/sd/h/heinzm/nat-study/runs/D2/part/<run>. Settings per run from args.txt (e3max = min(12,3*emax) default).

## Check5 rerun
tools/check5.py on all part runs reproduces data/check5-part.csv exactly (diff empty). Note: check5.py reads the code's kept.txt as input for cut runs, so its dE rows could not change; the no-cut and non-dE rows are unchanged as required. The independent builder is verified by the table above.

## Notes
- The F-D2-006 numbers 1849/8389 for dE2/dE4 (old rule) are superseded by this rule (kets 1474/11178 for the code lists, as before); not re-counted here at the ket level beyond the triple equality.
- count3b-dE.csv has the dE runs of part only (3 rows).
