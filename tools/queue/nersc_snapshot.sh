#!/bin/bash
# Hourly snapshot of NERSC's public status data (status API, planned outages, status pages).
# The queue-wait numbers on www.nersc.gov come from an Iris GraphQL query that this
# measurement does not call (see DECISIONS.md); the page HTML is saved for the record.
unset ${!SLURM_@}
S=/pscratch/sd/h/heinzm/nat-prep/queue/nersc
DATA=/pscratch/sd/h/heinzm/nat-prep-queue/experiment/prep/queue/data
mkdir -p "$S"
TS=$(date -u +%Y%m%dT%H%MZ)
curl -s -m 60 -o "$S/status_api_$TS.json" https://api.nersc.gov/api/v1.2/status
curl -s -m 60 -o "$S/outages_planned_$TS.json" https://api.nersc.gov/api/v1.2/status/outages/planned
curl -s -m 60 -o "$S/notes_$TS.json" https://api.nersc.gov/api/v1.2/status/notes
curl -sL -m 60 -o "$S/status_page_$TS.html" https://www.nersc.gov/users/status
python3 - "$S/status_api_$TS.json" "$S/outages_planned_$TS.json" "$TS" "$DATA/nersc_status.csv" <<'EOF'
import json, sys, os, csv
st, out, ts, csvp = sys.argv[1:5]
try:
    pm = [s for s in json.load(open(st)) if s.get("name") == "perlmutter"][0]
    status, desc, upd = pm.get("status"), pm.get("description"), pm.get("updated_at")
except Exception as e:
    status, desc, upd = "error", str(e)[:80], ""
try:
    o = [x for grp in json.load(open(out)) for x in grp if x.get("name") == "perlmutter"]
    nxt = ";".join("%s..%s %s" % (x["start_at"], x["end_at"], x["description"]) for x in o)
except Exception as e:
    nxt = "error " + str(e)[:80]
new = not os.path.exists(csvp)
with open(csvp, "a", newline="") as f:
    w = csv.writer(f)
    if new: w.writerow(["utc", "perlmutter_status", "description", "updated_at_pacific", "planned_outages_pacific"])
    w.writerow([ts, status, desc, upd, nxt])
EOF
