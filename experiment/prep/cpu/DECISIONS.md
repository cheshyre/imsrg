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
- 14:53 Two-body file appeared at 14:47 (2,170,877,327 bytes), unchanged 14:48-14:53 and gzip -t exit 0: ready. All further runs use NN+3N (NO2B, e3max=24, single precision) unless marked NN-only.
- 14:53 Calibration job (debug QOS) 16O emax=6 with compute_obdm and emax=8, to size the time limits of everything else.
- 14:53 Build choice: one regular job per build, 16O emax=10 NN+3N, 128 OpenMP threads bound close to cores 0-127, on three separate nodes at the same time. Node-to-node variation is checked later by repeating the winner.
- 14:53 OpenBLAS is a pthreads build; OPENBLAS_NUM_THREADS=1 is set in every run so that it does not start its own threads inside OpenMP regions. LibSci picks its OpenMP-aware variant itself.
- 14:53 Default nuclei: 16O and 48Ca (48Ca is the largest closed-shell nucleus in the study, so it is the expensive case; 40Ca costs about the same per emax).
- 15:13 Build choice: libsci-zen3. 16O emax=10 NN+3N, 128 threads: libsci-zen3 1114.4 s, libsci 1114.8 s, openblas-zen3 1130.1 s; peak RSS 27.9 GB for all three; identical energies. LibSci with and without -march=znver3 is a tie (0.04%); OpenBLAS is 1.4% slower. The run is not BLAS-bound, so the BLAS choice hardly matters. libsci-zen3 is used for everything else.
- 15:13 Per-transformation time of the density: the R2_p1 and R2_n1 transformations at the end of each run cost the same as one density element (emax=6: 2.30 s per R2 operator vs 2.26 s per density element). Every run carries Operators=R2_p1,R2_n1, so the per-transform time is measured at every emax, including emax=12 and 14, where the full density (504 and 720 transformations) would not fit the deadline.
- 15:13 Full densities run for 16O and 48Ca at emax=8 and 10 (190 and 322 transformations). At emax=12 only the per-transform time is measured; the total is computed from it and labeled as derived.
- 15:13 Every job gets --deadline=2026-12-16T05:30 PST (13:30 UTC), and a submission is skipped if now + limit is past 13:30 UTC.
- 15:13 Thread scaling: close = OMP_PLACES={0}:T, consecutive physical cores, so T<=16 stays in one NUMA domain; spread = OMP_PLACES=cores with OMP_PROC_BIND=spread over all 128 cores (all 8 memory controllers); none = no binding. Packing: run i gets the cores [i*T, (i+1)*T), which aligns with the NUMA domains.
- 15:14 NAT: 16O basis=NAT with emax=12/14/16 and emax_imsrg=8/10; 48Ca 14->10; and 16O basis=HF 14->10 as a reference for the cost of the NAT step.
- 15:14 IMSRG(3): 16O emax=6 with (emax_3body_imsrg, e3max_imsrg) = (2,6), (4,6), (4,8), (6,8), (4,10), (6,10), no operators; perturbative triples at emax=6, 8 and 10 with the default dE3max/OccNat3Cut (no cut). Limits of 4-8 h; a run that hits its limit is reported as a lower bound.
