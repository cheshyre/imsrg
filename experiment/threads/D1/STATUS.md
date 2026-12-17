Cycle 4, 2026-12-17T22:07Z, started.
F-D1-003 established: in truncated IMSRG(3) runs OccNat3Cut > 0 cuts all of IMSRG(3) unless NAT_occ_imsrg=true (build a5f1544, now products/D1/BUILD); transform bug found and fixed (27b2492, untested); crash and triples work under way.

Cycle 3, 2026-12-17T22:10Z. Done criteria met: 2 of 2 (charter); director items: 2 of 4 advanced to tests, 1 closed (dset).
- For Q3 and all IMSRG(3) threads: confirmed by runs (runs/D1/dset, checked): OccNat3Cut > 0 with emax_imsrg/e3max_imsrg/emax_3body_imsrg set gives ||Omega_3|| = 0 (no IMSRG(3) at all). Use a5f1544 with NAT_occ_imsrg=true (USAGE.md).
- Transform (B4/B5 at e_big > e_dens): cause was NAT_density_emax read as 0; fix 27b2492 building (63382131); xform2 test next cycle. Still do not use transform.
- Crash after step 0: no single variable separates crash/no-crash (data/crash_runs.csv); tests running: crashA openblas 63382696, crashB 4 threads 63382678, crashC smaller emax 63382679.
- Triples: code uses Omega.back() only; pert_triples_omega=bch in 0fb82ab (build 63382684), validation next cycle on Q3's tri-O16-B0-e6.
- Blocked by / needs: nothing. Node-hours: cpu 5.0 of 50 incl. queued (nat.py jobs), gpu 0.
