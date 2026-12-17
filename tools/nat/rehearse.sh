#!/bin/bash
# Rehearsal of the framework mechanics on Perlmutter, in its own work directory. Nothing is pushed.
# Usage: tools/nat/rehearse.sh [workdir]     (about 20 to 75 minutes, at most 0.2 CPU node-hours, 2 short Opus cycles)
# Checks: init, a headless `claude -p` call inside a cron-QOS job with the run's flags, a packed bundle of
# two build-check runs, one lead cycle with a worker, a second cycle woken by the finished job.
set -u
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd)
W=${1:-/pscratch/sd/h/heinzm/nat-rehearsal-$(date -u +%m%d%H%M)}
MAXMIN=${REHEARSE_MAX_MIN:-75}; STEP=${REHEARSE_STEP_S:-180}
mkdir -p "$W" || exit 1
export NAT_CONFIG=$W/config.json
python3 - "$REPO" "$W" <<'PY' || exit 1
import json, sys
repo, w = sys.argv[1:3]
cfg = json.load(open(repo + "/experiment/framework/config.json"))
cfg.update(workdir=w, repo_url=repo, push=False, min_gap_h=0.01,
           threads={"R0": {"start": "active", "max_cycles_per_day": 4, "cpu_node_hours": 1, "gpu_node_hours": 0}})
json.dump(cfg, open(w + "/config.json", "w"), indent=1)
PY
NAT="python3 $REPO/tools/nat/nat.py"
declare -A R
note(){ R[$1]=$2; echo "$(date -u +%H:%M:%S) $1: $2"; }

$NAT init > "$W/init.log" 2>&1 && note init PASS || { note init "FAIL (see $W/init.log)"; }
NAT="python3 $W/main/tools/nat/nat.py"
CLAUDE=$(python3 -c "import json;print(json.load(open('$W/state/env.json'))['claude_bin'])" 2>/dev/null || echo claude)
ACCT=$(python3 -c "import json;print(json.load(open('$NAT_CONFIG'))['accounts']['cpu'])")

# 1. headless call inside a cron-QOS job, with the same extra arguments as a cycle
PING=$(unset ${!SLURM_@}; sbatch --parsable -q cron -C cron -A "$ACCT" -c 2 -t 00:10:00 -J nat-rehearse-ping -o "$W/ping.slurm" \
  --wrap "unset \${!SLURM_@}; cd $W/main && env -u CLAUDECODE -u CLAUDE_CODE_ENTRYPOINT -u CLAUDE_CODE_SSE_PORT $CLAUDE -p 'Reply with the single word ok' --model sonnet --permission-mode auto --output-format json --settings $W/main/experiment/framework/agent-settings.json --append-system-prompt-file $W/main/experiment/framework/RULES.md > $W/ping.json 2> $W/ping.err" 2> "$W/ping.sbatch.err")
[ -n "$PING" ] && note ping-submit "PASS (job $PING)" || note ping-submit "FAIL ($(head -c 200 "$W/ping.sbatch.err"))"

# 2. a packed bundle of two build-check runs on one CPU node
cat > "$W/runs.txt" <<'RUNS'
chk_a 2bme=Minnesota fmt2=schematic emax=4 hw=20 A=16 reference=O16 valence_space=O16 method=magnus basis=HF Operators=R2_p1,R2_n1 compute_obdm=true
chk_b 2bme=Minnesota fmt2=schematic emax=4 hw=20 A=16 reference=O16 valence_space=O16 method=magnus basis=HF Operators=R2_p1,R2_n1 compute_obdm=true
RUNS
$NAT bundle --thread R0 --name chk --layout cpu-16x8 --build baseline --runs "$W/runs.txt" --time 00:10:00 > "$W/bundle.log" 2>&1 \
  && note bundle-submit "PASS ($(head -1 "$W/bundle.log"))" || note bundle-submit "FAIL ($(head -c 300 "$W/bundle.log"))"

# 3. pulses until both cycles and the bundle are through, or the time is up
end=$(( $(date +%s) + MAXMIN*60 ))
while [ "$(date +%s)" -lt "$end" ]; do
  $NAT pulse >> "$W/pulse.out" 2>&1
  grep -q '^done' "$W/threads/R0/lead/experiment/threads/R0/NEXT" 2>/dev/null && [ -f "$W/ping.json" ] && break
  sleep "$STEP"
done
$NAT pulse >> "$W/pulse.out" 2>&1

D=$W/threads/R0/lead/experiment/threads/R0
grep -q '"is_error": *false' "$W/ping.json" 2>/dev/null && grep -qi '"result": *"ok' "$W/ping.json" \
  && note ping "PASS (claude -p answered inside a cron job)" || note ping "FAIL ($(head -c 300 "$W/ping.err" "$W/ping.json" 2>/dev/null | tr '\n' ' '))"
for r in chk_a chk_b; do
  o=$W/runs/R0/chk/$r
  [ "$(cat "$o/rc" 2>/dev/null)" = "0" ] && grep -q 'Core Energy = -142.6496' "$o/out.txt" \
    && note "run-$r" "PASS ($(grep 'Maximum resident' "$o/time.txt" | tr -s ' '))" || note "run-$r" "FAIL (rc=$(cat "$o/rc" 2>/dev/null); $(tail -2 "$o/out.txt" 2>/dev/null | tr '\n' ' ' | head -c 200))"
done
c1=$W/state/cycles/R0/0001; c2=$W/state/cycles/R0/0002
grep -q '"rc": 0' "$c1/done.json" 2>/dev/null && note cycle1 "PASS ($(python3 -c "import json;d=json.load(open('$c1/result.json'));print('cost %.2f, turns %s' % (d.get('total_cost_usd',0), d.get('num_turns')))" 2>/dev/null))" \
  || note cycle1 "FAIL ($(tail -c 300 "$c1/stderr.txt" 2>/dev/null | tr '\n' ' '))"
grep -q '"without_extra_args": true' "$c1/done.json" 2>/dev/null && note cycle1-args "FAIL (claude rejected the settings or rules arguments; see $c1/stderr.first.txt)" || note cycle1-args PASS
ls "$D"/tasks/*/RESULT.md > /dev/null 2>&1 && note worker "PASS (RESULT.md written)" || note worker "FAIL (no RESULT.md under $D/tasks)"
[ -n "$(git -C "$W/threads/R0/lead" log --oneline nat-experiment/main..HEAD 2>/dev/null)" ] && note commit PASS || note commit "FAIL (no commit on the thread branch)"
grep -q -- '-142.649' "$D/ANSWER.md" 2>/dev/null \
  && note answer "PASS ($(head -1 "$D/ANSWER.md"); second cycle woken by the finished job: $([ -f "$c2/done.json" ] && echo yes || echo no))" \
  || note answer "FAIL (see $c2 and $D/ANSWER.md)"
grep -q '| R0 |' "$W/main/experiment/STATUS.md" 2>/dev/null && note status PASS || note status FAIL
WAKE=$(python3 -c "import json;print(json.load(open('$W/state/state.json')).get('wake_id') or '')" 2>/dev/null)
[ -n "$WAKE" ] && { note wake-job "PASS (job $WAKE, cancelled now)"; scancel "$WAKE"; } || note wake-job "FAIL (no wake-up job id)"
sacct -X -n -j "$PING" -o JobID,State,Elapsed,MaxRSS > "$W/ping.sacct" 2>&1

{ echo "# Rehearsal $(date -u +%FT%TZ)"; echo; echo "Work directory: $W"; echo; echo "| Check | Result |"; echo "|---|---|"
  for k in init ping-submit ping bundle-submit run-chk_a run-chk_b cycle1 cycle1-args worker commit answer status wake-job; do echo "| $k | ${R[$k]:-not run} |"; done; } > "$W/REHEARSAL.md"
cat "$W/REHEARSAL.md"
grep -q FAIL "$W/REHEARSAL.md" && exit 1 || exit 0
