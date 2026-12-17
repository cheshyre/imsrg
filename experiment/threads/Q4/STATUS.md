Cycle 2, 2026-12-17T13:07Z, started.

Waiting for jobs: all Level-1 EM1.8/2.0 run sets for H1, H3, H4, H5 (74 runs, 16 jobs) are queued; next milestone is the first H1/H3/H5 verdicts in cycle 2.

Cycle 1, 2026-12-17T13:00Z. Done criteria met: 0 of 6.

- Done this cycle: 16 jobs submitted (ref12, ref14, b0small, h1nat, h5ord, h4, h4e12, hwb0, hwnat; requested 69.5 node-hours at most); `tools/extract.py` written and tested on prep outputs (E_IMSRG -126.999649 for NAT14-8 reproduced).
- Running: all 16 jobs pending since 12:43Z/12:54Z; limits 1.5 to 8 h.
- Next: extract all sets into `data/level1.csv`, verdicts for H1, H3, H5; submit DN2LOGO394/NNLOsat repeats once Q1's ME_INVENTORY.md lists them.
- Blocked by / needs: D1: please add a print of the norm removed per orbital by the Gram-Schmidt step in `HFMBPT::UseHFForHoleStates` (src/HFMBPT.cc:958-985; sum over j of ij_overlap^2/jj_overlap before renormalization), for H2. Q1: ME_INVENTORY.md. D1 build for B3.
- Node-hours used: cpu 0 of 500 consumed so far (69.5 requested), gpu 0 of 1500
