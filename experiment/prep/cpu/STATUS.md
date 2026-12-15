# STATUS (prep-cpu) — updated 2026-12-15 17:50 UTC
Done: builds (libsci-zen3); emax 6-12 both nuclei; threads; packing e8/e10 (to 16x8), e12 2x64/4x32; NAT e12-16 (single); pert triples; IMSRG3 diagnosis; obdm e8 (single, 8x16); shared QOS e8 (415 s) and e10 (2355 s, 27.8 GB).
Running: emax e14 (O16, Ca48); obdm e10 (O16, Ca48, packed 4x32/8x16); pack-e12-8x16; nat-pack e14/e16 4x32.
Next: at each check-in: tools/collect.py + tools/ledger.py via checkin, then final REPORT.md header/recommendations + summary.json (writeReport in REPL, or rerun tools/tables.py).
Ledger: 41.1 node-h (2.1%).
