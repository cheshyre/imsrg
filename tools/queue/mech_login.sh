#!/bin/bash
# Mechanics tests run from a login node. Every command is echoed with its output to data/mechanics.log.
export TZ=UTC
LOG=/pscratch/sd/h/heinzm/nat-prep-queue/experiment/prep/queue/data/mechanics.log
L=/pscratch/sd/h/heinzm/nat-prep/queue/logs
t() { echo "### $(date -u +%FT%TZ) [$1]" >> $LOG; shift; echo "\$ $*" >> $LOG; "$@" >> $LOG 2>&1; echo "[exit $?]" >> $LOG; sleep 2; }
P="-A m5410 -C cpu -t 00:05:00 -o $L/%x-%j.out"
case "$1" in
access)
  t workflow-qos sbatch --test-only -q workflow $P -J prep-q-mech-wf --wrap "date"
  t workflow-qos-cron sbatch --test-only -q workflow -A m5410 -C cron -t 00:05:00 -J prep-q-mech-wf --wrap "date"
  t overrun sbatch --test-only -q overrun $P -N 1 -J prep-q-mech-ov --wrap "date"
  t shared_overrun sbatch --test-only -q shared_overrun $P -n 1 -c 2 -J prep-q-mech-sov --wrap "date"
  t interactive-batch sbatch --test-only -q interactive $P -N 1 -J prep-q-mech-int --wrap "date"
  t holiday_cpu sbatch --test-only -q holiday_cpu $P -N 1 -J prep-q-mech-hol --wrap "date"
  t premium-NOT-SUBMITTED echo "premium not tested (forbidden by rule 4)"
  t preempt-short sbatch --test-only -q preempt $P -N 1 -J prep-q-mech-pre --wrap "date"
  t debug-too-long sbatch --test-only -q debug -A m5410 -C cpu -t 00:45:00 -N 1 -J prep-q-mech-dbg --wrap "date"
  t shared-full-node sbatch --test-only -q shared -A m5410 -C cpu -t 00:10:00 -n 1 -c 256 -J prep-q-mech-shf --wrap "date"
  t shared-half-node sbatch --test-only -q shared -A m5410 -C cpu -t 00:10:00 -n 1 -c 128 -J prep-q-mech-shh --wrap "date"
  t gpu-wrong-account sbatch --test-only -q regular -A m5410 -C gpu -t 00:10:00 -N 1 -J prep-q-mech-gacct --wrap "date"
  t cpu-on-gpu-account sbatch --test-only -q regular -A m5410_g -C cpu -t 00:10:00 -N 1 -J prep-q-mech-cacct --wrap "date"
  t regular-49h sbatch --test-only -q regular -A m5410 -C cpu -t 49:00:00 -N 1 -J prep-q-mech-49 --wrap "date"
  ;;
cron)
  t cron-from-login sbatch -q cron -A m5410 -C cron -t 00:05:00 -J prep-q-mech-cronlogin -o $L/%x-%j.out --wrap "date -u; hostname"
  t cron-begin-10min sbatch -q cron -A m5410 -C cron -t 00:05:00 --begin=now+10minutes -J prep-q-mech-cronbegin -o $L/%x-%j.out --wrap "date -u; hostname"
  t cron-begin-3cpu sbatch --test-only -q cron -A m5410 -C cron -t 00:05:00 -c 3 --begin=now+10minutes -J prep-q-mech-cronbig --wrap "date"
  t cron-begin-2cpu sbatch --test-only -q cron -A m5410 -C cron -t 00:05:00 -c 2 --begin=now+10minutes -J prep-q-mech-cron2 --wrap "date"
  t cron-25h sbatch --test-only -q cron -A m5410 -C cron -t 25:00:00 --begin=now+10minutes -J prep-q-mech-cron25 --wrap "date"
  t cron-24h sbatch --test-only -q cron -A m5410 -C cron -t 24:00:00 --begin=now+10minutes -J prep-q-mech-cron24 --wrap "date"
  t cron-begin-30days sbatch --test-only -q cron -A m5410 -C cron -t 00:05:00 --begin=now+30days -J prep-q-mech-cron30d --wrap "date"
  t cron-no-constraint sbatch --test-only -q cron -A m5410 -t 00:05:00 -J prep-q-mech-cronnoc --wrap "date"
  t cron-sbatch-inside sbatch -q cron -A m5410 -C cron -t 00:05:00 -J prep-q-mech-cronsub -o $L/%x-%j.out /pscratch/sd/h/heinzm/nat-prep-queue/tools/queue/mech_cron_child.sh login-cron-job
  ;;
dep)
  A=$(sbatch --parsable -q shared -A m5410 -C cpu -t 00:05:00 -n 1 -c 2 --mem 2G -J prep-q-mech-depA -o $L/%x-%j.out --wrap "sleep 30; exit 0")
  echo "### $(date -u +%FT%TZ) [dep] A=$A (exit 0)" >> $LOG
  t dep-afterok-on-success sbatch --parsable -q shared -A m5410 -C cpu -t 00:05:00 -n 1 -c 2 --mem 2G -d afterok:$A -J prep-q-mech-depB -o $L/%x-%j.out --wrap "date -u"
  D=$(sbatch --parsable -q shared -A m5410 -C cpu -t 00:05:00 -n 1 -c 2 --mem 2G -J prep-q-mech-depD -o $L/%x-%j.out --wrap "sleep 30; exit 1")
  echo "### $(date -u +%FT%TZ) [dep] D=$D (exit 1)" >> $LOG
  t dep-afterok-on-failure sbatch --parsable -q shared -A m5410 -C cpu -t 00:05:00 -n 1 -c 2 --mem 2G -d afterok:$D -J prep-q-mech-depC -o $L/%x-%j.out --wrap "date -u"
  t dep-afterany-on-failure sbatch --parsable -q shared -A m5410 -C cpu -t 00:05:00 -n 1 -c 2 --mem 2G -d afterany:$D -J prep-q-mech-depE -o $L/%x-%j.out --wrap "date -u"
  t singleton-1 sbatch --parsable -q shared -A m5410 -C cpu -t 00:05:00 -n 1 -c 2 --mem 2G -d singleton -J prep-q-mech-single -o $L/%x-%j.out --wrap "date -u; sleep 60; date -u"
  t singleton-2 sbatch --parsable -q shared -A m5410 -C cpu -t 00:05:00 -n 1 -c 2 --mem 2G -d singleton -J prep-q-mech-single -o $L/%x-%j.out --wrap "date -u; sleep 60; date -u"
  t singleton-3 sbatch --parsable -q shared -A m5410 -C cpu -t 00:05:00 -n 1 -c 2 --mem 2G -d singleton -J prep-q-mech-single -o $L/%x-%j.out --wrap "date -u; sleep 60; date -u"
  ;;
esac
