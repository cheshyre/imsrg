#!/bin/bash
# Q3 wrapper: D2 build c63d4c3 (threebody_cut, contains D1 a5f1544) with OMP_STACKSIZE=1G.
export OMP_STACKSIZE=1G
exec /pscratch/sd/h/heinzm/nat-study/builds/c63d4c3/libsci-zen3/imsrg++ "$@"
