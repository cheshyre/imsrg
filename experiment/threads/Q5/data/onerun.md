# onerun: readers with density+matrix from one run (w1) minus default partners (es8, eb14, tb10)

Energies measured, differences derived (keV; dRch 1e-4 fm). Rows: 8. Gate = density gate (w1/partner).

| reader | E | E_partner | dE_keV | dRch_1e4fm | gate | cause | args_diff |
|---|---|---|---|---|---|---|---|
| em1820_ca40_B5_eb14_tb10_es8_w1 | -342.934229 | -342.934083 | -0.146 | 0.1 | ok/ok |  | none |
| em1820_ca48_B5_eb14_tb10_es8_w1 | -413.600056 | -413.600147 | 0.091 | 0.2 | ok/ok |  | none |
| nnlosat_ca40_B4_eb14_tb10_es8_w1 | -322.470915 | -322.481029 | 10.114 | 0.6 | ok/ok |  | none |
| nnlosat_ca40_B5f_eb14_tb10_es8_w1 | -315.857694 | -315.859557 | 1.863 | 0.5 | ok/ok |  | none |
| nnlosat_ca40_B5h_eb14_tb10_es8_w1 | -315.569793 | -315.571532 | 1.739 | 0.7 | ok/ok |  | none |
| nnlosat_o16_B4_eb14_tb10_es8_w1 | -125.239564 | -125.245535 | 5.971 | 0.9 | ok/ok |  | none |
| nnlosat_o16_B5f_eb14_tb10_es8_w1 | -123.663407 | -123.660542 | -2.865 | 0.3 | ok/ok |  | none |
| nnlosat_o16_B5h_eb14_tb10_es8_w1 | -123.593397 | -123.590911 | -2.486 | 0.6 | ok/ok |  | none |

## Cost of the densities (wall_s from time.txt Elapsed; steps = flow lines with >=15 columns)

The two em1820 default densities ran with 16 threads (runs/Q1/d10), the w1 ones with 32: their wall ratios are not at equal layout (F-Q5-009).

| density | wall_s w1 | steps w1 | wall_s default | steps default | ratio wall | ratio steps | default dir |
|---|---|---|---|---|---|---|---|
| d_em1820_ca40_B2_eb14_ed10_w1 | 15805 | 125 | 35585 | 125 | 0.444 | 1.000 | /pscratch/sd/h/heinzm/nat-study/runs/Q1/d10/Ca40_EM1820_B2_ebig14_edens10 |
| d_em1820_ca48_B2_eb14_ed10_w1 | 17210 | 131 | 38077 | 130 | 0.452 | 1.008 | /pscratch/sd/h/heinzm/nat-study/runs/Q1/d10/Ca48_EM1820_B2_ebig14_edens10 |
| d_nnlosat_ca40_B2_eb14_ed10_w1 | 21495 | 103 | 40944 | 102 | 0.525 | 1.010 | /pscratch/sd/h/heinzm/nat-study/runs/Q5/trunch/d_nnlosat_ca40_B2_eb14_ed10 |
| d_nnlosat_o16_B2_eb14_ed10_w1 | 13532 | 107 | 22851 | 105 | 0.592 | 1.019 | /pscratch/sd/h/heinzm/nat-study/runs/Q5/trunch/d_nnlosat_o16_B2_eb14_ed10 |
