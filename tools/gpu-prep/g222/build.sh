#!/bin/bash
# Build the g222 benchmark against the existing CPU build's static libraries.
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
SRC=$(cd "$H/../../../src" && pwd)
B=$(printenv B || echo /pscratch/sd/h/heinzm/nat-prep/gpu/builds/cpu)
OUT=$(printenv OUT || echo /pscratch/sd/h/heinzm/nat-prep/gpu/builds/g222)
module load PrgEnv-gnu cray-libsci cudatoolkit >/dev/null 2>&1 || true
module unload craype-accel-nvidia80 >/dev/null 2>&1 || true
mkdir -p "$OUT"
MATH=$(dirname "$CUDA_HOME")/../math_libs/$(basename "$CUDA_HOME")/lib64
nvcc -O3 -std=c++17 -arch=sm_80 -ccbin g++ -c "$H/g222_gpu.cu" -o "$OUT/g222_gpu.o"
CC -O3 -DNDEBUG -std=gnu++14 -fopenmp -I"$SRC" -I"$SRC/armadillo" -I"$SRC/half/include" -c "$H/g222.cc" -o "$OUT/g222.o"
CC -O3 -march=znver3 -DNDEBUG -std=gnu++14 -fopenmp -c "$H/g222_cpuflat.cc" -o "$OUT/g222_cpuflat.o"
cd "$B"
CC -O3 -fopenmp "$OUT/g222.o" "$OUT/g222_cpuflat.o" "$OUT/g222_gpu.o" -o "$OUT/g222" -Wl,--start-group libVersion.a libHFMBPT.a libUnitTest.a libReferenceImplementations.a libIMSRGSolver.a libGenerator.a libimsrg_util.a libM0nu.a libReadWrite.a libHartreeFock.a libJacobi3BME.a libCommutator.a libCommutator232.a libCommutator331.a libDarkMatterNREFT.a libRPA.a libOperator.a libTwoBodyME.a libThreeBodyME.a libThreeBodyStorage_iso.a libThreeBodyStorage_pn.a libThreeBodyStorage_no2b.a libThreeBodyStorage_mono.a boost_src/libIMSRGBoostZip.a libThreeBodyStorage.a libThreeLegME.a libModelSpace.a libIMSRGProfiler.a libAngMomCache.a libPwd.a libAngMom.a -Wl,--end-group \
  /usr/lib64/libgsl.so /usr/lib64/libgslcblas.so -L"$CUDA_HOME/lib64" -L"$MATH" -lcublas -lcudart -Wl,-rpath,"$MATH" -Wl,-rpath,"$CUDA_HOME/lib64"
echo "built $OUT/g222"
