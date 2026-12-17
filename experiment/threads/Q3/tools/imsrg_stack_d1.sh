#!/bin/bash
# Q3 wrapper: D1 build e8c2cef (reads NAT_density_file) with OMP_STACKSIZE=1G.
export OMP_STACKSIZE=1G
exec /pscratch/sd/h/heinzm/nat-study/builds/e8c2cef/libsci-zen3/imsrg++ "$@"
