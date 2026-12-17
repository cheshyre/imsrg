# Result Q3-5-C

Both frozen-HF14 control bundles were submitted and are pending: job 63382261 (q3-hf14-n7, 4 runs) and job 63382262 (q3-hf14-i2, 2 runs). Nothing has run yet.

## Numbers
- 63382261 nat-Q3-q3-hf14-n7-000 PENDING, 5.0 h requested, 4 runs: n7 e4/e6/e8 plus i2-e4 (measured, `nat.py jobs --thread Q3`)
- 63382262 nat-Q3-q3-hf14-i2-000 PENDING, 1.5 h requested, 2 runs: i2 e6/e8 (measured, same source)
- `ls /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-hf14-{n7,i2}/*/args.txt | wc -l` gives 6 (measured). The run directories are under /pscratch/sd/h/heinzm/nat-study/runs/Q3/q3-hf14-n7 and q3-hf14-i2.
- Run files (wc -l): n7 file 4 lines, i2 file 2 lines (measured). The run-file checks in step 1 were done by reading the lines. The `i2-O16-B0x14-e4` run is the fourth line of the n7 file, so the 4-slot n7 job is full.

## Notes
- The n7 file holds i2-e4 as its 4th line, as the card's counts of 4 and 2 imply. The card's check that "i2-* lines contain no IMSRG3" applies to that line too, and it holds.
