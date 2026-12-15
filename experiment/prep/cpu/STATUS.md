# STATUS (prep-cpu) — updated 2026-12-15 19:20 UTC
Done: builds (libsci-zen3); emax 6-12 both nuclei; threads; packing e8/e10 (to 16x8), e12 2x64/4x32/8x16 (5676 s, 458 GB total); NAT e12-16 (single), NAT 4x32 e14->10 (3211 s) and e16->10 (4992 s, 95 GB); pert triples; IMSRG3 diagnosis; obdm e8 (single, 8x16); shared QOS e8 (415 s) and e10 (2355 s, 27.8 GB).
Running: emax e14 (O16, Ca48); obdm e10 (O16, Ca48, packed 4x32/8x16); Ca48 packing e10 16x8, e12 8x16 (submitted 19:20).
Next: at each check-in: tools/collect.py + tools/ledger.py via checkin, then final REPORT.md header/recommendations + summary.json (writeReport in REPL, or rerun tools/tables.py).
Ledger: 51.6 node-h (2.6%). Expected: O16 e14 ~20 UTC, O16 obdm e10 ~20 UTC, Ca48 obdm e10 ~00 UTC (estimates).
