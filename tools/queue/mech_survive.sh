#!/bin/bash
# Leave two tiny jobs pending across the 2026-12-16 maintenance on purpose (begin after it ends),
# so that after the maintenance one can check whether pending jobs survive (sacct -n -X --name=...).
export TZ=UTC
LOG=/pscratch/sd/h/heinzm/nat-prep-queue/experiment/prep/queue/data/mechanics.log
L=/pscratch/sd/h/heinzm/nat-prep/queue/logs
{
echo "### $(date -u +%FT%TZ) [maintenance-survival]"
echo '$ sbatch -q cron -A m5410 -C cron -t 00:02:00 --begin=2026-12-17T08:00:00 -J prep-q-mech-survive-cron --wrap "date -u"'
sbatch -q cron -A m5410 -C cron -t 00:02:00 --begin=2026-12-17T08:00:00 -J prep-q-mech-survive-cron -o $L/%x-%j.out --wrap "date -u; hostname"
echo '$ sbatch -q shared -A m5410 -C cpu -n 1 -c 2 --mem 2G -t 00:02:00 --begin=2026-12-17T08:00:00 -J prep-q-mech-survive-shared --wrap "date -u"'
sbatch -q shared -A m5410 -C cpu -n 1 -c 2 --mem 2G -t 00:02:00 --begin=2026-12-17T08:00:00 -J prep-q-mech-survive-shared -o $L/%x-%j.out --wrap "date -u; hostname"
echo "Check after the maintenance: sacct -X -n -S 2026-12-15 --name=prep-q-mech-survive-cron,prep-q-mech-survive-shared -o JobID,JobName%30,State,Submit,Start,End"
} >> $LOG 2>&1
