#!/bin/sh
# two, vary, forms, holes one after another, one process
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-edges || exit 1
P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
ST=D:/choptuik-edges-out/in/states2,D:/choptuik-edges-out/in/states,D:/choptuik-edges-out/in/holes,hp/data/lowD_states,D:/choptuik-scalarw-out/in/states
for set in two vary forms holes; do
    echo "$(date -u +%H:%M) $set"
    nice -n 10 $P solver/newmath/round_edges.py run $set --states=$ST --procs=1
    echo "$(date -u +%H:%M) $set exit $?"
done
