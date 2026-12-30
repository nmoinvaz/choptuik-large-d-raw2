#!/bin/bash
# fam.sh ROUND J D: solution 2's three data families and solution 1's, tuned with the edge on the past light cone; two processes each
cd ~/Source/out-nullfix/cone || exit 1; export OPENBLAS_NUM_THREADS=1; P="nice -n 10 $HOME/Source/venv-1326k/bin/python -B -u cone_run.py"; R=$1; mkdir -p $R; O="--J=$2 --d=$3 --procs=2 --stages=4 --low=.052 --high=.1"
r() { local t=$1; shift; $P "$@" $O > $R/$t.log 2>&1; echo "$t rc $? $(date -u +%H:%M)" >> $R/done.log; }
r a s2_a_2.txt -2.7e-4 -2.4e-4 & r b s2_b_2.txt 0 5e-6 & r c s2_c_2.txt -5e-6 0 & r s1 s1_c_2.txt -1e-3 1e-3 &
wait; echo "ended $(date -u +%H:%M)" > $R/end
