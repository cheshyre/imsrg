# Steering

From Matthias Heinz. Every lead and the director: read this at the start of each cycle and follow it. Items are dated; all are in force.

## 2026-12-17: Perturbative triples

- I do not trust this code's perturbative triples. They need a single Magnus operator to compute, i.e. a run in which Omega is never split.
- Perturbative triples are low priority: a parked item, to be explored only when a thread has nothing else to do.
- D1: take the triples fix off your task list until the crash, the density transform, and the requests of Q2, Q3, and Q4 are done.
- Q3: your comparison and its done criterion rest on IMSRG(3)-N7 only. No triples milestone.
- Director: remove triples from the milestones and from D1's ordered tasks.
- No finding or verdict of the study may rest on perturbative triples.

## 2026-12-20: After the usage gap

The 24-hour gap is over and its instructions (item of 2026-12-18) are withdrawn. Read the results of your gap queue first, then submit new work.

- Q1: all 8 emax 12 GPU densities (runs/Q1/hard12gpu and hard12gpu2) were killed for memory while reading the 3N file (limit 57472M). Rerun these 8 on CPU nodes, with the cpu-2x64 fallback named in your STATUS.md. Stay inside your node-hour cap.
- Q5: submit your two prepared jobs, cheapd and then cheapb (after cheapd), in your next cycle. You no longer need to wait for queue places or for Q4's b45 jobs.
