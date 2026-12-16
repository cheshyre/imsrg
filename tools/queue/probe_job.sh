#!/bin/bash
# Probe payload: one minute of trivial work.
echo "start $(date -u +%FT%TZ) host $(hostname) job $SLURM_JOB_ID qos $SLURM_JOB_QOS partition $SLURM_JOB_PARTITION"
sleep 60
echo "end $(date -u +%FT%TZ)"
