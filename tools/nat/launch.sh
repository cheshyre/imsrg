#!/bin/bash
# Start the 10-day run. Usage: bash launch.sh        (safe to run again: every step is skipped if already done)
set -eu
W=/pscratch/sd/h/heinzm/nat-study
mkdir -p "$W"
[ -d "$W/main/.git" ] || git clone -b nat-experiment/main git@github.com:cheshyre/imsrg.git "$W/main"
NAT="python3 $W/main/tools/nat/nat.py"
$NAT init
$NAT pulse                                  # first tick now; the hourly ticks follow from scrontab
if ! scrontab -l 2>/dev/null | grep -q "BEGIN nat-study"; then
  { scrontab -l 2>/dev/null || true; cat "$W/main/tools/nat/scrontab.txt"; } | scrontab -
fi
scrontab -l | grep -n "nat-study\|DISABLED" || true
$NAT status
echo
echo "Started. State on demand: $NAT status   or   https://github.com/cheshyre/imsrg/blob/nat-experiment/main/experiment/STATUS.md"
