Open: no density has been computed yet; the first IMSRG(2) densities (16O, 40Ca, 48Ca at e_dens 8) are queued. Confidence: open.

## Supporting findings

None yet. Products in preparation: `/pscratch/sd/h/heinzm/nat-study/products/Q1/ME_INVENTORY.md` (sizes done, HF energies pending); densities under `products/Q1/densities/` after G0 and T1-T3 pass.

## Known so far (not a finding)

- MP2 occupations are not output by the code (`src/HFMBPT.cc`, `GetNaturalOrbitals`); the MP2 side of the comparison needs thread D1's MP2 density.
