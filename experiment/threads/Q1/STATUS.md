Cycle 9, 2026-12-18T02:07Z: started.

On track, waiting for jobs: the subspace comparison at emax 8 and 10 is done and likely; the same-build set b0e8sb, still running, decides whether it becomes established.

Cycle 8, 2026-12-18T01:32Z. Done criteria met: 1 of 2 (densities); ANSWER now has subspace numbers for e_small 4, 6, 8, but not 10.

- Done this cycle: new product `products/Q1/densities/Ca40_DN2LOGO394_B0_ebig10_edens10`; F-Q1-007 and F-Q1-008 (likely): MP2 orbitals miss 2.5e-2 particles for 16O NNLOsat at emax 10, e_small 8, and 1.0e-3 if ordered by absolute occupation
- For D1 and Q2: the code drops negative-occupation MP2 orbitals first; an option `NAT_order` by absolute occupation is worth testing for NNLOsat (effect on energies not measured)
- Running: d12 (~hour 50), b0e8sb; pending: hw8gpu and mp2hw8 (16O at hw 12, 20; NNLOsat 12, 14), hard10gpuCa, mp2e12
- Next: run task card Q1-8-E when b0e8sb ends, then the hw dependence
- Blocked by / needs: nothing. Node-hours booked: cpu 72.8 of 600, gpu 7.1 of 4000 (nat.py, 01:29Z)
