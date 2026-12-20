# Cheap e_dens runs against partner (default density)

Variant minus partner. Source: run directories in the csv. Subspace: e_small 6, occupation (2j+1 weighted) in partner density inside the variant's top-K orbital space minus the same for the partner's own (K = (e_small-l)//2+1 per l,j,tz; derived).

## Ca40

| run | dE (MeV) | traceZ-8 | traceN-N | dR2_p1 | dR2_n1 | max d_gamma (abs vals) | max d_eig [block] | subspace diff | N_comm (ratio) | n_Magnus | wall s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ca40_EM1820_B0_e8_eta2 | 1.782e-03 | -2.7e-09 | -2.6e-09 | -1.872e-01 | -1.938e-01 | 1.05e-03 (1.05e-03) | 1.07e-03 (0, 1, 1) | -2.089e-06 | 10441 (0.966) | 11 (partner 11) | 2096 (partner 1901) |
| Ca40_EM1820_B0_e8_eta3 | 1.642e-05 | -2.6e-09 | -2.6e-09 | -1.295e-02 | -1.310e-02 | 8.02e-05 (8.02e-05) | 3.78e-05 (0, 1, 1) | -8.207e-09 | 10546 (0.976) | 11 (partner 11) | 2121 (partner 1901) |
| Ca40_EM1820_B0_e8_ns | -7.050e-01 | 0.0e+00 | 0.0e+00 | 3.291e-01 | 3.524e-01 | 7.46e-03 (7.46e-03) | 7.54e-03 (0, 1, -1) | -2.398e-05 | 4283 (0.396) | 1 (partner 11) | 1184 (partner 1901) |
| Ca40_EM1820_B0_e8_w1 | -1.760e-02 | 2.0e-10 | 2.0e-10 | 1.087e-02 | 1.171e-02 | 2.52e-04 (2.52e-04) | 2.55e-04 (0, 1, -1) | -2.191e-08 | 5567 (0.515) | 4 (partner 11) | 1293 (partner 1901) |

## O16

| run | dE (MeV) | traceZ-8 | traceN-N | dR2_p1 | dR2_n1 | max d_gamma (abs vals) | max d_eig [block] | subspace diff | N_comm (ratio) | n_Magnus | wall s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| O16_EM1820_B0_e8_eta2 | 2.100e-03 | -4.3e-09 | -4.3e-09 | -8.771e-02 | -9.030e-02 | 1.44e-03 (1.44e-03) | 1.43e-03 (1, 1, 1) | -7.725e-07 | 5970 (0.929) | 6 (partner 6) | 1461 (partner 1232) |
| O16_EM1820_B0_e8_eta3 | 4.468e-05 | -4.3e-09 | -4.3e-09 | -1.207e-02 | -1.221e-02 | 1.90e-04 (1.90e-04) | 7.17e-05 (1, 3, 1) | -2.014e-08 | 6060 (0.943) | 6 (partner 6) | 1480 (partner 1232) |
| O16_EM1820_B0_e8_ns | -3.190e-01 | 0.0e+00 | 0.0e+00 | 1.090e-01 | 1.135e-01 | 5.39e-03 (5.39e-03) | 5.39e-03 (1, 1, 1) | -2.283e-06 | 3754 (0.584) | 1 (partner 6) | 992 (partner 1232) |
| O16_EM1820_B0_e8_w1 | -4.292e-02 | 3.0e-10 | 3.0e-10 | 1.497e-02 | 1.568e-02 | 6.99e-04 (6.99e-04) | 6.96e-04 (1, 1, 1) | -4.338e-08 | 3725 (0.580) | 2 (partner 6) | 997 (partner 1232) |
