Waiting for jobs: no B1/B2/B4/B5 run has finished yet; T4 was redesigned after its build gave wrong numbers, and the rebuild a2e0edd is pending.

Cycle 3, 2026-12-18, in progress. Done criteria met: 0 of 2.

- Cause of the build TIMEOUT: scale factor read as 0, so the check flow diverged (47d593f must not be used). Scaling the bare interaction is also no perturbative limit; T4 now scales the normal-ordered two-body part.
- GPU- and CPU-written HF-basis densities agree (0 sign flips, 1e-15); d8own and dependents cancelled, replaced by p8b and p10h.
- Next: see PLAN.md, "Next cycles".
