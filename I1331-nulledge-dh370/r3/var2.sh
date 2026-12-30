#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r3
run() { nice -n 10 $PY variants.py 640 "$@" >> var2.jsonl 2>> var2.err; }
run -9.9091e-6 rc1.0 rcutf=1.0 &
run -9.9091e-6 rc1.1 rcutf=1.1 &
run -9.9091e-6 rc1.19 rcutf=1.19 &
run 0 rc1.1_p0 rcutf=1.1 &
wait
echo done > var2.done
