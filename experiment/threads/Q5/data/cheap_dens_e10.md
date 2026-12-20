# Cheap e_dens runs against partner (default density)

Variant minus partner. Source: run directories in the csv. Subspace: e_small 8, occupation (2j+1 weighted) in partner density inside the variant's top-K orbital space minus the same for the partner's own (K = (e_small-l)//2+1 per l,j,tz; derived).

## Ca40

| run | dE (MeV) | traceZ-8 | traceN-N | dR2_p1 | dR2_n1 | max d_gamma (abs vals) | max d_eig [block] | subspace diff | N_comm (ratio) | n_Magnus | wall s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ca40_EM1820_B0_e10_eta2 | 1.826e-03 | -4.3e-09 | -4.1e-09 | -1.935e-01 | -2.017e-01 | 1.07e-03 (1.07e-03) | 1.08e-03 (0, 1, 1) | -3.933e-07 | 17046 (0.979) | 11 (partner 11) | 8039 (partner 30795) |
| Ca40_EM1820_B0_e10_eta3 | 2.095e-05 | -4.3e-09 | -4.0e-09 | -1.641e-02 | -1.661e-02 | 9.15e-05 (9.15e-05) | 4.82e-05 (0, 1, 1) | -3.416e-09 | 17160 (0.986) | 11 (partner 11) | 8127 (partner 30795) |
| Ca40_EM1820_B0_e10_w1 | -1.680e-02 | 2.0e-10 | 2.0e-10 | 1.079e-02 | 1.175e-02 | 2.49e-04 (2.49e-04) | 2.52e-04 (0, 1, -1) | -2.770e-09 | 8668 (0.498) | 4 (partner 11) | 4391 (partner 30795) |

## O16

| run | dE (MeV) | traceZ-8 | traceN-N | dR2_p1 | dR2_n1 | max d_gamma (abs vals) | max d_eig [block] | subspace diff | N_comm (ratio) | n_Magnus | wall s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| O16_EM1820_B0_e10_eta2 | 2.033e-03 | -5.1e-09 | -5.5e-09 | -8.400e-02 | -8.694e-02 | 1.43e-03 (1.43e-03) | 1.43e-03 (1, 1, 1) | -9.245e-08 | 9647 (0.954) | 6 (partner 6) | 4617 (partner 17005) |
| O16_EM1820_B0_e10_eta3 | 3.943e-05 | -5.0e-09 | -5.5e-09 | -1.157e-02 | -1.171e-02 | 1.65e-04 (1.65e-04) | 6.85e-05 (1, 3, 1) | -1.029e-09 | 9753 (0.965) | 6 (partner 6) | 4683 (partner 17005) |
| O16_EM1820_B0_e10_w1 | -4.215e-02 | 4.0e-10 | 4.0e-10 | 1.460e-02 | 1.537e-02 | 6.95e-04 (6.95e-04) | 6.92e-04 (1, 1, 1) | -3.802e-09 | 5444 (0.538) | 2 (partner 6) | 2904 (partner 17005) |
