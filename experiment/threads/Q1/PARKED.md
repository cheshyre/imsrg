# Parked items of thread Q1

(none)
- (none parked; note) Cross-node run-to-run determinism of B1 untested; cost 0.6 cpu node-h if ever needed. Not followed.
- B0-vs-B1/B2 occupation offset at 16O e8 (1.8%, F-Q1-003): e_big 14 vs basis not separated. Would need a B2 run at e_big 8 -> 8 (cheap, ~0.1 cpu node-h, cpu-32x4 slot). Not followed yet.
- WITHDRAWN (cycle 12): the request for a `NAT_order` by absolute occupation. The code already orders this way (F-Q1-008). Related: the printed `occ_nat` column is stale after the re-sort (found by Q4, confirmed by Q1's checker).
