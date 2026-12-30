#!/bin/sh
# conv.sh D...: in/*_D<D>_*.npz to s/start_<D>.rts on 96 points
cd /Users/nathan/Source/out-low4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for D in "$@"; do
  nice -n 10 /Users/nathan/Source/venv-1326k/bin/python /Users/nathan/Worktrees/choptuik-large-d/low4/solver/rt/log_to_rt.py in/*4_D${D}_M*.npz s/start_$D.rts --M=96 --nodes=0.06,0.17,0.28,0.385,0.49,0.595,0.7,0.8,0.9 > s/start_$D.log 2>&1
  echo "D $D exit $?"; tail -3 s/start_$D.log
done
