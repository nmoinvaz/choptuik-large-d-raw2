#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r6
run() { nice -n 10 $PY trunc.py 640 -0.04 "$@" >> trunc1.jsonl 2>> trunc1.err; }
run 1.0 & run 1.2 & wait
run 0.85 & run 0.7 & wait
run 1.1 & run 1.5 & wait
echo done > trunc1.done
