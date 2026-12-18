Cycle 16, 2026-12-18T19:10Z, running: real4, real4n, memomega read, all agree (drafting F-D2-017); waiting for ca48.

Gap queue: close (63437597, 63437599, 63437600; c63d4c3: stronger 48Ca list, frozen orbitals) and final (63437601, 63437602; after D1 build 63410782: repeats on 43f9269).
On track, waiting for jobs: cut storage and the projection reference agree in energy and radius in every finished pair, all in 16O; next milestone hour 144.

Cycle 15, 2026-12-18T11:08Z, closed. Done criteria met: checks 1, 3 (projection reference), 4, 5. Partly: check 2.

- Done this cycle: no new result. The one finished job (n7e4b-j, 63408241) was already evaluated in cycle 14; its raw output was read again and matches (s = j: -141.961455734 MeV). Product unchanged: products/D2/BUILD = c63d4c3.
- Queued: real4/j-r-dE4, real4n, memomega, ca48 (7 small shared jobs, all pending).
- Next: tools/check2.py on these sets, one finding with nat-checker, then `done`. Blocked by / needs: nothing.
- FOR THE DIRECTOR: IMSRG(3) radii from builds without commit 97a9ca8d (incl. products/D1 a5f1544) are unreliable; energies are fine (F-D2-012). The N7 radius also depends on the Omega splitting (0.0030 fm^2, 16O Minnesota emax 3).
- Node-hours: cpu 3.0 of 100 (nat.py jobs, incl. pending), gpu 0 of 100.
