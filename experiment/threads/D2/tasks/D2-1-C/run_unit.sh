#!/bin/bash
export OMP_NUM_THREADS=8
B=/pscratch/sd/h/heinzm/nat-study/builds/c13a0ed
cd "$(dirname "$0")"
$B/libsci-zen3/unit_test emax=2 reference=He4 > unit_emax2_He4.log 2>&1
echo "rc=$?" >> unit_emax2_He4.log
