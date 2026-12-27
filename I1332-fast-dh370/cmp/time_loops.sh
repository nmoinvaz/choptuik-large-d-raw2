#!/bin/bash
# usage: time_loops.sh CASE THREADS...  (CASE 64 or 128; THREADS 0 means the Python path); appends "case threads seconds" to timing.txt
cd /home/nathan/Worktrees/choptuik-large-d/wip-i1332-fast/solver/cauchy
export OUTER_FAST=$PWD/outer_fast/target/release/outerfast OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 OUTER_CONE=/home/nathan/Source/out-1332g/data/cone_data.csv
PY=/home/nathan/Source/venv-1326k/bin/python
case "$1" in
64) C="12:64:4 --s0=0.12 --J=77 --Jc=350 --tol=1e-88 --bits=576 --send=2" ;;
128) C="67.2623:128:7 --s0=0.12 --J=76 --Jc=346 --tol=1e-87 --bits=572 --send=2" ;;
esac
case=$1; shift
for t in "$@"; do
  o="--fast --threads=$t"; [ "$t" = 0 ] && o=""
  a=$(date +%s.%N)
  nice -n 10 $PY outer_patch.py run $C $o > /home/nathan/Source/out-1332fast/cmp/time_${case}_t${t}.last 2>&1
  b=$(date +%s.%N)
  echo "$case $t $(echo "$b - $a" | bc -l) $(date -u +%H:%M)" >> /home/nathan/Source/out-1332fast/cmp/timing.txt
done
