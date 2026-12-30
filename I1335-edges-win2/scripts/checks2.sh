#!/bin/sh
# the controls of round_edges.py and their mutations, each exit code
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-edges || exit 1
P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
for m in none coupling cone start form; do
    if [ $m = none ]; then a=; else a=--mutate=$m; fi
    echo "$(date -u +%H:%M) check $a"
    nice -n 10 $P solver/newmath/round_edges.py check $a --procs=3
    rc=$?
    echo "$(date -u +%H:%M) check $a exit $rc"
done
