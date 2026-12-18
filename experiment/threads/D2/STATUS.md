Cycle 12, 2026-12-18T08:07Z: started (cycle 11 was cut off)

Cycle 11, 2026-12-18T05:07Z: started

On track, waiting for jobs: cut storage and projection now agree in energy and radius in 6 partial-list pairs (5 lists); check 2 still lacks the real interaction, partial occupation lists at reduced e3max, emax_3body 4, and the native emax_3body truncation; next milestone hour 144.

Cycle 10, 2026-12-18T04:36Z (closed). Done criteria met: checks 1, 3 (projection reference), 4, 5. Partly: check 2.

- Done this cycle: F-D2-012 (radius fixed; write bug cost 0.0050 fm^2, a third of the N7 radius correction), F-D2-013 (8 of 8 pairs equal), F-D2-011 addendum (comm330ss in 16O); all checked, 012 and 013 restated.
- Running, as small shared jobs: rest of e3proj, prodreg, lowE3f, real4, n7e4, nosplit, occE6.
- Next: tools/check2.py on each finished set; prodreg decides products/D2/BUILD.
- Blocked by / needs: nothing.
- FOR THE DIRECTOR: IMSRG(3) radii from builds without commit 97a9ca8d (all D1 builds so far, incl. products/D1 a5f1544) are unreliable; energies are fine. Q3's N7 sets on disk request no operators. Small runs start faster as `--qos shared --cpus 16` than as regular bundles.
- Node-hours used: cpu 4.4 of 100 (incl. pending requests), gpu 0 of 100.
