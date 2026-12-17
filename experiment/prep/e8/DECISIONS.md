# Decisions (prep-e8)

- 09:22 Probes: tools/queue/probe_round.py does not fit (different grid, writes into experiment/prep/queue, 24/48 h only as estimates). Submitted the 7 required sleep-60 shapes directly with sbatch (prep-e8-probe-<round>-<shape>).
- 09:23 CPU build: reused /pscratch/sd/h/heinzm/nat-prep/cpu/builds/libsci-zen3/imsrg++; build check on the login node (4 threads, a few seconds) PASS: EHF -104.7160805, Core -142.649636, OBDM_trace_Z 7.9999999998, R2_p1_IMSRG 53.786476645077. No rebuild.
- 09:23 Rehearsal (Part F) started right after the CPU build check, in the background.
- 09:24 GPU build: reused /pscratch/sd/h/heinzm/nat-prep/gpu/builds/gpu2/imsrg++ (IMSRG_USE_GPU=ON, comm122+comm222; the build the GPU REPORT measured with job_gB2pack*.sh). Its build check runs at the start of GPU job d-a; if it fails, Part D results are discarded.
- 09:24 Run wrapper experiment/prep/e8/tools/run1.sh (adapted from tools/run1.sh): /usr/bin/time -v peak RSS, timestamped output for the phase split, RSS sampled every 10 s, GPU memory per process via nvidia-smi.
- 09:24 C1 "alone": NAT14-8 and NAT12-8 share one node but each is pinned to its own socket (cores 0-31 and 64-95). Interference through memory bandwidth is small at 32 threads per 64-core socket; saves one node and one queue wait.
- 09:24 Phase split: setup = start to first flow step (3N read, HF, natural orbitals, normal ordering); flow = first flow step to Core Energy; density = OBDM computation; rest = operators/output.
- 09:25 Part D runs in GPU **shared** slots (1 GPU + 16 cores + 64 GB, i.e. exactly a quarter node) instead of full GPU nodes: the queue report says GPU regular full nodes wait hours to days, GPU shared minutes. A run in a 1-GPU slot sees the same resources as one of 4 runs packed on a node, so per-node-hour figures = 4 x per slot. D4 (NAT14-8 on a GPU node) is measured as one offload run in a 2-GPU slot (128 GB) for its host memory; the count per 256 GB node is derived.
- 09:25 Part D jobs are submitted at once, in parallel with the digit check (D1), not after it, because of the time box. If D1 fails, the other D results are reported as invalid.
- 09:25 Cancelled my own first submission of d-a..d-d (63352934-37) before they started: they ran imsrg++ in the batch step without srun --gpus; resubmitted with one `srun -n1 -c32 --gpus=1` step that starts all runs of the job.
- 09:25 Part E: OMP_STACKSIZE=1G for the IMSRG(3) runs (one of the open hypotheses for the earlier crash; costs nothing).
