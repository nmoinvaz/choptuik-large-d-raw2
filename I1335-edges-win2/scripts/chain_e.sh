#!/bin/sh
# the step-size cases added to forms, then the holes, one process
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-edges || exit 1
P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
ST=D:/choptuik-edges-out/in/states2,D:/choptuik-edges-out/in/states,D:/choptuik-edges-out/in/holes,hp/data/lowD_states,D:/choptuik-scalarw-out/in/states
for a in "forms --resume" "holes"; do
    echo "$(date -u +%H:%M) $a"
    nice -n 10 $P solver/newmath/round_edges.py run $a --states=$ST --procs=1
    rc=$?
    echo "$(date -u +%H:%M) $a exit $rc"
done
