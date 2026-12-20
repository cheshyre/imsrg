# Cheap e_dens runs against partner (default density)

Variant minus partner. Source: run directories in the csv. Subspace: e_small 6, occupation (2j+1 weighted) in partner density inside the variant's top-K orbital space minus the same for the partner's own (K = (e_small-l)//2+1 per l,j,tz; derived).

## Ca40

| run | dE (MeV) | traceZ-8 | traceN-N | dR2_p1 | dR2_n1 | max d_gamma (abs vals) | max d_eig [block] | subspace diff | N_comm (ratio) | n_Magnus | wall s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ca40_NNLOsat_B0_e8_eta2 | 2.083e-03 | -3.6e-09 | -3.6e-09 | 3.301e-01 | 3.130e-01 | 1.35e-03 (1.35e-03) | 4.60e-04 (0, 1, -1) | -5.854e-06 | 12717 (0.955) | 13 (partner 14) | 2216 (partner 2991) |
| Ca40_NNLOsat_B0_e8_w1 | 2.095e-02 | 5.0e-10 | 5.0e-10 | 4.752e-03 | 4.701e-03 | 5.22e-05 (5.22e-05) | 4.97e-05 (0, 1, 1) | -2.066e-08 | 6831 (0.513) | 5 (partner 14) | 1695 (partner 2991) |

## O16

| run | dE (MeV) | traceZ-8 | traceN-N | dR2_p1 | dR2_n1 | max d_gamma (abs vals) | max d_eig [block] | subspace diff | N_comm (ratio) | n_Magnus | wall s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| O16_NNLOsat_B0_e8_eta2 | 1.750e-03 | -7.8e-09 | -7.9e-09 | 9.547e-02 | 8.731e-02 | 1.57e-03 (1.57e-03) | 1.04e-03 (1, 1, -1) | -3.995e-06 | 7852 (0.969) | 8 (partner 8) | 1660 (partner 1908) |
| O16_NNLOsat_B0_e8_w1 | 5.301e-03 | -5.0e-10 | -4.0e-10 | 1.104e-02 | 1.178e-02 | 3.08e-04 (3.08e-04) | 3.14e-04 (1, 1, 1) | -1.357e-07 | 4447 (0.549) | 3 (partner 8) | 1142 (partner 1908) |
