#!/bin/bash
# lane.sh OUTDIR STATEDIR K:J:M ...   one harmonics run per entry, in order
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
out=$1; sd=$2; shift 2
cd /home/nathan/Worktrees/choptuik-large-d/avgpull/solver/newmath
for e in "$@"; do
  IFS=: read k J M <<< "$e"
  nice -n 10 /home/nathan/Source/venv-1326k/bin/python pull_average.py harmonics $sd/n$k.txt --J=$J --M=$M --H=${HLIST:-all,12,8,4,2,0} --csv=$out/n${k}_J${J}M${M}.csv > $out/n${k}_J${J}M${M}.log 2>&1 < /dev/null
done
