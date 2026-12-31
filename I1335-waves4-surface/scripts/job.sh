#!/bin/sh
# usage: job.sh NAME SCRIPT ARGS...   one run of a script of solver/newmath, one thread, lowest priority, logged
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
O=C:/Users/nathan/Source/out-waves4; name=$1; shift
cd C:/Users/nathan/Worktrees/choptuik-large-d/waves4/solver/newmath
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') $*" > $O/logs/$name.log
nice -n 10 C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe -u $O/peak.py "$@" >> $O/logs/$name.log 2>&1
echo "exit $? $(date -u '+%Y-%m-%d %H:%M:%S')" >> $O/logs/$name.log
