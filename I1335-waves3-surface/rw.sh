#!/bin/sh
# usage: rw.sh NAME BG L [ring_waves options]   ring_waves.py rates, one thread, below normal priority, logged
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
O=C:/Users/nathan/Source/out-waves3; name=$1; bg=$2; l=$3; shift 3
cd C:/Users/nathan/Worktrees/choptuik-large-d/waves3/solver/newmath
mkdir -p $O/rw
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') $bg $l $*" > $O/logs/$name.log
nice -n 10 C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe -u ring_waves.py rates $bg $l --csv=$O/rw/$(basename $bg .npz)_l${l}_$name.csv "$@" >> $O/logs/$name.log 2>&1
echo "exit $? $(date -u '+%Y-%m-%d %H:%M:%S')" >> $O/logs/$name.log
