#!/bin/bash
# Build imsrg++ on Perlmutter (prep session 2, GPU port).
# Usage: tools/build-perlmutter-gpu.sh <builddir> [extra cmake args...]
#   CPU baseline:   tools/build-perlmutter-gpu.sh /path/build-cpu
#   GPU (Step B):   tools/build-perlmutter-gpu.sh /path/build-gpu -DIMSRG_USE_GPU=ON
set -euo pipefail
BUILD=${1:?builddir}; shift
SRC=$(cd "$(dirname "$0")/../src" && pwd)
module load PrgEnv-gnu cray-libsci >/dev/null 2>&1 || true
# The CPU build must not pull in CUDA (craype-accel-nvidia80 makes CC link libcudart/GTL).
if [[ " $* " == *"IMSRG_USE_GPU=ON"* ]]; then
  module load cudatoolkit craype-accel-nvidia80 >/dev/null 2>&1 || true
else
  module unload craype-accel-nvidia80 >/dev/null 2>&1 || true
fi
CMAKE=${CMAKE:-$(ls ~/.local/perlmutter/python-3.13/*/lib/python3.13/site-packages/cmake/data/bin/cmake 2>/dev/null | tail -1)}
CMAKE=${CMAKE:-cmake}
mkdir -p "$BUILD"
"$CMAKE" -S "$SRC" -B "$BUILD" -DCMAKE_CXX_COMPILER=CC -DCMAKE_C_COMPILER=cc \
  -DIMSRG_BUILD_PYTHON_BINDINGS=OFF -DCMAKE_BUILD_TYPE=Release \
  -DBoost_DIR="$(cd "$(dirname "$0")" && pwd)/cmake-boost-shim" "$@" 2>&1 | tail -20
"$CMAKE" --build "$BUILD" --target imsrg++ -j ${NJ:-8} 2>&1 | tail -20
{
  echo "date: $(date -u)"; echo "host: $(hostname)"
  echo "commit: $(git -C "$SRC" rev-parse HEAD) $(git -C "$SRC" status --porcelain | wc -l) dirty files"
  echo "cmake: $("$CMAKE" --version | head -1)"; echo "args: $*"
  echo "compiler: $(CC --version | head -1)"
  echo "modules:"; module -t list 2>&1
  echo "ldd:"; ldd "$BUILD/imsrg++" | grep -Ei "sci|blas|lapack|cuda|gomp"
} > "$BUILD/BUILDINFO"
echo "built $BUILD/imsrg++"
