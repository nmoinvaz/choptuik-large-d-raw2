#!/bin/sh
# conv.sh D...: in/npz/*_D<D>_M*.npz to s/start_<D>.rts on 96 points, as I1326-low4-mm5/logs/conv.sh
cd /home/nathan/Source/out-s4fill
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for D in "$@"; do
  nice -n 10 /home/nathan/Source/venv-1326s5/bin/python /home/nathan/Worktrees/choptuik-large-d/s4fill/solver/rt/log_to_rt.py in/npz/*4_D${D}_M*.npz s/start_$D.rts --M=96 --nodes=0.06,0.17,0.28,0.385,0.49,0.595,0.7,0.8,0.9 > s/start_$D.log 2>&1
  echo "D $D exit $?"; tail -2 s/start_$D.log
done
