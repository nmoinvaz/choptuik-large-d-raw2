#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r3
run() { nice -n 10 $PY cluster.py 640 -9.9091e-6 "$@" >> cl1.jsonl 2>> cl1.err; }
run k1_4001 1 4001 &
run k2_4001 2 4001 &
run k2_8001 2 8001 &
run k3_8001 3 8001 &
wait
echo done > cl1.done
