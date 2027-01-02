#!/bin/bash
# lanes.sh NAME D STATE...   predict at D from the states, then the residual of the start
cd /home/nathan/Source/out-below35
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
n=$1; d=$2; shift 2
nice -n 10 ./flow_period_new predict sol/pr_$n.txt "$@" d=$d > logs/pr_$n.log 2>&1
nice -n 10 ./flow_period_new resid sol/pr_$n.txt > logs/resid_$n.log 2>&1
tail -n 1 logs/resid_$n.log >> logs/resid_all.txt
echo "$n" >> logs/resid_names.txt
