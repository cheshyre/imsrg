Cycle 4, 2026-12-18T03:07Z, started.
Waiting for jobs: no B1/B2/B4/B5 run has finished yet; 160 runs are queued at e_big 8 and 10, and T4 was redesigned and waits for its rebuild (a2e0edd, job 63393870).
Cycle 3, closed 2026-12-18T02:13Z. Done criteria met: 0 of 2.

- Build 47d593f is rejected: the scale factor was read as 0 and its check flow diverged. Scaling the bare interaction is also no perturbative limit (two-body Trel stays), so T4 now scales the normal-ordered two-body part (`scale_residual`). Gate G2 stays open: B4/B5 runs of Q2 and Q3 remain pilots.
- GPU- and CPU-written 16O HF-basis densities agree (0 sign flips, 1e-15; data/hf_sign_test.csv). d8own, p8 and two dependents were cancelled while pending and replaced by p8b (96 runs); p10h and p10hca (40 runs) are new. B0 references: data/b0_refs.csv.
- Next: when CHECK of a2e0edd passes, bundle t4 and run tools/t4_analyze.py; extract finished sets and make the first table.
- Blocked by / needs: Q1 d12 (e_small 10), D1 transform (e_dens 8 vs 10).
- Node-hours: cpu 24.3 of 400 including queued jobs, gpu 0 (nat.py, 02:12Z).
