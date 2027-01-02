#!/bin/bash
# solve.sh NAME THREADS IN KEYS...   flow_period solve IN -> sol/NAME.txt, log logs/NAME.log, result line in logs/done.txt
cd /home/nathan/Source/out-below35
n=$1; t=$2; i=$3; shift 3
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=$t
nice -n 10 ./flow_period_new solve $i sol/$n.txt "$@" > logs/$n.log 2>&1
echo "$n rc=$? $(date -u '+%F %H:%M')" >> logs/done.txt
