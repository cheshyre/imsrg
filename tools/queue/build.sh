#!/bin/bash
# Build imsrg++ for Perlmutter CPU nodes (login node, at most 8 cores).
set -euo pipefail
SRC=${1:-$(cd "$(dirname "$0")/../.." && pwd)/src}
BUILD=${2:-/pscratch/sd/h/heinzm/nat-prep/queue/build}
module load cmake/3.30.2
mkdir -p "$BUILD"
cmake -S "$SRC" -B "$BUILD" -DIMSRG_BUILD_PYTHON_BINDINGS=OFF -DCMAKE_BUILD_TYPE=Release \
  -DBoost_DIR="$(cd "$(dirname "$0")" && pwd)/boost-shim"
if ! cmake --build "$BUILD" --target imsrg++ -j 8; then
  echo "retrying with -lz"
  cmake -S "$SRC" -B "$BUILD" -DCMAKE_CXX_STANDARD_LIBRARIES=-lz
  cmake --build "$BUILD" --target imsrg++ -j 8
fi
ls -la "$BUILD"/imsrg++ || find "$BUILD" -name 'imsrg++' -type f
