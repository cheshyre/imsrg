Done criteria met: T5 passes at 16O 8->6 and 14->8 (|dE0| = 0 at 9 decimals, checked), and products/D1/{BUILD,USAGE.md,TESTS.md} exist (build e8c2cef); (d) and other-basis densities still open.

Cycle 2, 2026-12-17T14:45Z. Done criteria met: 2 of 2. Product announced: /pscratch/sd/h/heinzm/nat-study/products/D1 (BUILD = builds/e8c2cef/libsci-zen3/imsrg++).

- Done this cycle: T5 14->8 extracted and confirmed by checker (F-D1-001 established); products written; code reading found that truncation to emax_imsrg resets occ_nat used by OccNat3Cut (F-D1-003, likely, not yet run); fix behind NAT_occ_imsrg in commit a5f1544.
- Note for IMSRG(3) threads (unverified until set dset runs): with emax_imsrg/emax_3body_imsrg/e3max_imsrg set, OccNat3Cut sees occupations 0/1, not NAT occupations.
- Running: build a5f1544 (63362817, pending). Build a1e4b71 cancelled (superseded).
- Next: when a5f1544 is built, card D1-2-D submits sets xform and dset; then H2/H3/H4 checks, BUILD -> a5f1544.
- Blocked by / needs: nothing.
- Node-hours used: cpu 4.6 of 50 (nat.py jobs), gpu 0 of 100.
