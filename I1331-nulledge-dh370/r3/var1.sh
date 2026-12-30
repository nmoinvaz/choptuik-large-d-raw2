#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r3
P=-9.9091e-6
run() { nice -n 10 $PY variants.py 640 $P "$@" >> var1.jsonl 2>> var1.err; }
run base &
run trig11 trig=1.1 &
run eps03 eps=0.3 &
run cfl025 cfl=0.25 &
wait
run th01 theta=0.1 &
run dp8 dp=8 &
run eps01 eps=0.1 &
run cfl025trig11 cfl=0.25 trig=1.1 &
wait
echo done > var1.done
