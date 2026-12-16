#!/bin/bash
# Add (install) or remove (remove) the prep-q block in the user's scrontab, keeping all other entries.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
TMP=$(mktemp /pscratch/sd/h/heinzm/nat-prep/queue/scrontab.XXXXXX)
scrontab -l 2>/dev/null | grep -v '^no crontab' | sed '/^# BEGIN prep-q/,/^# END prep-q/d' > "$TMP" || true
if [ "${1:-install}" = install ]; then cat "$HERE/scrontab.txt" >> "$TMP"; fi
if [ -s "$TMP" ]; then scrontab "$TMP"; else scrontab -r; fi
cp "$TMP" /pscratch/sd/h/heinzm/nat-prep/queue/scrontab.last; rm -f "$TMP"
scrontab -l
