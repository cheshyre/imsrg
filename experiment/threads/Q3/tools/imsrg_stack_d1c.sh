#!/bin/bash
# Q3 wrapper: merged build 43f9269 (density transform to larger e_big, threebody_cut) with OMP_STACKSIZE=1G.
export OMP_STACKSIZE=1G
exec /pscratch/sd/h/heinzm/nat-study/builds/43f9269/libsci-zen3/imsrg++ "$@"
