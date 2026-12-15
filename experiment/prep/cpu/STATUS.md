# STATUS (prep-cpu) — updated 2026-12-15 15:43 UTC
Done: builds (libsci-zen3 chosen); emax 6/8/10 both nuclei; packing e8; threads 32/64/128; pert triples e6/8/10; IMSRG(3) diagnosis (segfaults with >1 thread, OOM at e6).
Running: emax e12/e14 (O16, Ca48); obdm e8/e10 full; NAT e12-16; threads 8/16; packing e10 8x16; obdm packing (e8 8x16, e10 4x32/8x16).
Next: when e12 memory is known, packing test at e12 (4x32?); then write REPORT.md/summary.json (tools/collect.py, tools/ledger.py).
Ledger: 16.5 node-h (0.8%).
