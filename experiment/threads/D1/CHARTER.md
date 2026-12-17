# Charter D1: Basis tooling (development)

**Goal.** The code can (a) write the MP2 one-body density to a file, (b) read a one-body density from a file and build natural orbitals from it, in the pure and in the hybrid (HF occupied states) variant, (c) build frozen natural orbitals (particle block only), and (d) set the occupations used by the three-body cuts from that density.

The density file format is the `_OBDM.dat` format written by `compute_obdm=true` (`src/imsrg_util.cc`, `WriteOneBodyDensityMatrix`). Mind the basis: the IMSRG density is given in the basis of the IMSRG calculation (a truncated HF or natural-orbital basis), the MP2 density in the HF basis of the large space. The tooling must carry a density back to the oscillator basis through the stored transformation, and document how.

## Work

1. Read `src/HFMBPT.cc` and `src/imsrg++.cc` (how `basis=NAT`, `use_HF_reference_in_NAT`, and the truncation to `emax_imsrg` work). Write what you learn into `knowledge/nat-construction.md`: this is a deliverable, the new code will be built from it.
2. Implement (a) and (b) behind new input parameters (default: old behavior). One code-editing agent per checkout: `nat.py worktree add --thread D1 --task <name>`.
3. Test T5, the done criterion: the MP2 density written to file and read back reproduces the built-in B1 and B2 energies within 1e-6 MeV (16O, e_big = 8, e_small = 6; then e_big = 14, e_small = 8).
4. Implement (c) and (d). Test (c) against B2 at the level of expectation: frozen natural orbitals leave the occupied HF orbitals unchanged.
5. Print the norm removed per orbital in the hybrid orthogonalization (needed by Q4 for H2).
6. Optional, only if it is simple: let one run build the basis once and then do several truncations (`emax_imsrg` values or orderings) in sequence. A natural-orbital run spends 91 to 96% of its time in the setup (`INPUTS.md`), so this would cut the cost of every e_small scan several times. Ask the director before spending more than two cycles on it.

## Product

`<workdir>/products/D1/BUILD` (one line: path of the tested binary), `<workdir>/products/D1/USAGE.md` (the new parameters with one example input line each), and the test outputs. Announce it in `STATUS.md`.

## Done when

T5 passes and the product files exist. Milestone: hour 60. After that, serve requests from Q2, Q4, Q5 written in their `STATUS.md`.

## Rules for code

- Small commits, each builds. Never change the behavior of existing parameters.
- Every build passes the build check before use (`nat.py build` runs it).
- The code is disposable; the knowledge files are not.
