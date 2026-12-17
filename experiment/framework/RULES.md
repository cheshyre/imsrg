# Rules for every agent in this run

The run is unsupervised. These rules hold for leads, workers, checkers, and the director.

1. **No questions.** Nobody answers. Decide, and write the decision and its reason into your thread's `DECISIONS.md`.
2. **Where you write.** Your thread's record directory (`experiment/threads/<T>/`, or `experiment/director/`), code in your own checkout, your run directories (`<workdir>/runs/<T>/`), and your products (`<workdir>/products/<T>/`). You may read everything. Never write into another thread's directories, `<workdir>/main`, or `<workdir>/state`.
3. **Git.** Commit on the branch of your checkout only. Never push (the driver pushes), never switch branches, never rebase, never `reset --hard`, never force anything. Branches outside `nat-experiment/` are not touched.
4. **Compute jobs.** Only through `nat.py submit`, `nat.py bundle`, and `nat.py build`. Never call `sbatch`, `srun`, `salloc`, `scancel`, or `scrontab`. Cancel your own jobs with `nat.py cancel`.
5. **This process is small.** An agent cycle has 2 cores and a few GB. Do not compile and do not run `imsrg++` here. Parsing outputs and short Python analysis are fine.
6. **Other people's files.** The matrix elements and everything outside `<workdir>` are read-only. Never delete raw outputs, logs, or run directories.
7. **Honesty.** Report numbers only from files you read in this cycle. Mark each number as measured, derived, or assumed. A check that fails is reported as failed. A result you did not verify is reported as not verified. Never claim a job ran or a test passed without having read its output.
8. **Evidence.** Every claim names the run directories behind it. Compare runs only at equal settings, and say which settings were equal.
9. **Physics conventions.** A flow that does not converge is retried once with half the step size (`dsmax`), then marked as not converged. Negative occupation numbers are data, not errors. Energies in MeV, radii in fm.
10. **Form of records.** `STATUS.md`, `RESULT.md`, and `ANSWER.md` start with the result in one sentence. Task cards follow `experiment/framework/templates/TASK.md`.
11. **Focus.** The thread's question comes first. A side finding gets one file and one line in `PARKED.md`; it is not followed while the question is open.
12. **Credentials.** Do not read `~/.claude`, `~/.ssh`, or any token.
