#!/bin/bash
# Q3 wrapper: baseline imsrg++ with OMP_STACKSIZE=1G, as in the prep-e8 Part E IMSRG(3)-N7 runs.
export OMP_STACKSIZE=1G
exec /pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++ "$@"
