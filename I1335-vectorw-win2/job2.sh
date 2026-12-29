#!/bin/bash
# usage: job.sh NAME ARGS..  (one thread, lowest priority; skipped when scan/NAME.csv exists)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-vectorw
o=D:/choptuik-vectorw-out
name=$1; shift
[ -f $o/scan/$name.csv ] && exit 0
mkdir $o/scan/$name.lock 2>/dev/null || exit 0
trap "rmdir $o/scan/$name.lock" EXIT
t0=$(date +%s)
nice -n 10 C:/Users/nathan/Source/venv-i1274/Scripts/python.exe solver/newmath/vector_waves.py rates "$@" --csv=$o/scan/$name.tmp > $o/logs/$name.log 2>&1
c=$?
[ $c = 0 ] && mv $o/scan/$name.tmp $o/scan/$name.csv
echo "$(date -u '+%H:%M:%S') $name exit $c $(($(date +%s)-t0)) s" >> $o/logs/jobs_done.log
