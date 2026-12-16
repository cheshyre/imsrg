#!/bin/bash
# Watch the matrix-element directory every 10 minutes (for up to 2 h 30 min) and mark a
# file ready when its size has not changed for >= 5 minutes and it passes its check:
# 3N file exactly 51,715,949,000 bytes; 2-body file passes gzip -t.
ME=/pscratch/sd/h/heinzm/MEs/1820_EM_magic
F2=$ME/TwBME-HO_NN-only_N3LO_EM500_srg1.8_hw16.0_emax16_e2max32.me2j.gz
F3=$ME/NO2B_ThBME_3NFJmax15_1.8_2.0_EM_IS_hw16.0_ms18_36_24.stream.bin
OUT=/pscratch/sd/h/heinzm/nat-prep/queue/me_status.log
for i in $(seq 1 16); do
  for f in "$F2" "$F3"; do
    tag=$(basename "$f")
    [ -f "/pscratch/sd/h/heinzm/nat-prep/queue/READY_$tag" ] && continue
    if [ ! -f "$f" ]; then echo "$(date -u +%FT%TZ) missing $tag" >> $OUT; continue; fi
    s1=$(stat -c %s "$f"); m=$(stat -c %Y "$f"); age=$(( $(date +%s) - m ))
    ok=no
    if [ $age -ge 300 ]; then
      if [[ "$f" == *.gz ]]; then gzip -t "$f" && ok=yes
      else [ "$s1" = 51715949000 ] && ok=yes; fi
    fi
    echo "$(date -u +%FT%TZ) $tag size=$s1 mtime_age_s=$age ready=$ok" >> $OUT
    [ $ok = yes ] && touch "/pscratch/sd/h/heinzm/nat-prep/queue/READY_$tag"
  done
  sleep 600
done
