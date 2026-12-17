#!/bin/bash
# Build imsrg++ on Perlmutter CPU nodes.
# Usage: tools/build-perlmutter.sh <variant> [build_root] [jobs]
#   variant: libsci      Cray LibSci (OpenMP), CMake Release flags (-O3 -DNDEBUG)
#            libsci-zen3 Cray LibSci (OpenMP), -O3 -march=znver3
#            openblas-zen3 system OpenBLAS (/usr/lib64/libopenblas.so.0), -O3 -march=znver3, LibSci unloaded
# Writes <build_root>/<variant>/imsrg++ and BUILDINFO next to it.
set -euo pipefail
variant=${1:?variant}
root=${2:-/pscratch/sd/h/heinzm/nat-prep/cpu/builds}
jobs=${3:-8}
src=$(cd "$(dirname "$0")/../src" && pwd)
tools=$(cd "$(dirname "$0")" && pwd)

module unload cudatoolkit craype-accel-nvidia80 gpu 2>/dev/null || true
module load cpu 2>/dev/null || true
module load cmake/3.30.2
extra=()
case $variant in
  libsci)        flags="" ;;
  libsci-zen3)   flags="-march=znver3" ;;
  openblas-zen3) flags="-march=znver3"; module unload cray-libsci
                 extra=(-DBLA_VENDOR=OpenBLAS -DBLAS_LIBRARIES=/usr/lib64/libopenblas.so.0) ;;
  *) echo "unknown variant $variant"; exit 1 ;;
esac
bdir=$root/$variant
mkdir -p "$bdir"; cd "$bdir"
CC=cc CXX=CC cmake "$src" -DIMSRG_BUILD_PYTHON_BINDINGS=OFF -DCMAKE_BUILD_TYPE=Release \
   -DCMAKE_CXX_FLAGS="$flags" -DCMAKE_C_FLAGS="$flags" -DCMAKE_CXX_STANDARD_LIBRARIES=-lz \
   -DBoost_DIR="$tools/cmake/boost-shim" "${extra[@]}" > cmake.log 2>&1
make -j"$jobs" imsrg++ unit_test > make.log 2>&1
{
  echo "variant: $variant"
  echo "date: $(date -u +%FT%TZ)"
  echo "host: $(hostname)"
  echo "commit: $(git -C "$src" rev-parse HEAD) ($(git -C "$src" rev-parse --abbrev-ref HEAD))"
  echo "compiler: $(CC --version | head -1)"
  echo "CXX_FLAGS: $flags + CMAKE Release ($(grep CMAKE_CXX_FLAGS_RELEASE: CMakeCache.txt | cut -d= -f2))"
  echo "BLAS: $(grep '^BLAS_LIBRARIES' CMakeCache.txt || true) $(grep -i 'Found BLAS' cmake.log || true)"
  echo "ldd blas: $(ldd imsrg++ | grep -iE 'sci|blas|lapack|gomp' | tr -s ' ' | tr '\n' ';')"
  echo "modules:"; module -t list 2>&1 | sed 's/^/  /'
} > BUILDINFO
echo "built $bdir/imsrg++"
