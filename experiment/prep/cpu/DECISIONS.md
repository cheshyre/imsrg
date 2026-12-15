# Decisions (prep session 1, CPU)

Times are UTC.

- 14:06 Set up a recurring check-in (cron 7,37 * * * *) before anything else, as the prompt requires.
- 14:07 Builds go in /pscratch/sd/h/heinzm/nat-prep/cpu/builds/<variant> (outside the clone, inside the allowed scratch dir). Build recipe: tools/build-perlmutter.sh.
- 14:07 CMake: module cmake/3.30.2 instead of pip (NERSC provides >=3.30). Modules cudatoolkit, craype-accel-nvidia80 and gpu are unloaded and cpu is loaded: this is a CPU build.
- 14:08 The system Boost (1.66 headers in /usr/include) has no BoostConfig.cmake, and src/CMakeLists.txt sets CMP0167 NEW (no FindBoost). Fix: a header-only shim, tools/cmake/boost-shim/BoostConfig.cmake, passed with -DBoost_DIR. This is build tooling only; no source changes.
- 14:08 -DCMAKE_CXX_STANDARD_LIBRARIES=-lz is always passed (harmless, avoids the zlib link problem named in the prompt).
- 14:10 Three build variants: libsci (CMake Release, -O3 -DNDEBUG, no arch flag; the craype-x86-milan target module is loaded anyway), libsci-zen3 (adds -march=znver3), openblas-zen3 (system OpenBLAS 0.3 pthreads build /usr/lib64/libopenblas.so.0, cray-libsci unloaded). No AOCL module exists on Perlmutter (module spider aocl finds nothing), so AOCL is not tested.
- 14:15 All three builds pass the build check (EHF, core energy, OBDM traces, R2_p1 and the OBDM difference of 7.0e-9 all match the reference).
- 14:16 The 3N file NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin is already complete: exactly 51,715,949,000 bytes, last modified 2024-07-19, so it is stable. The two-body file TwBME-...emax16_e2max32.me2j.gz is not in the directory yet. The file being transferred is a different one (.NO2B_half_..._ms18_36_28, temporary name); this session does not use it.
