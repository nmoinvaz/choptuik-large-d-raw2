#!/bin/bash
cd /home/nathan/Source/out-i89box/partE
export OMP_NUM_THREADS=10 OPENBLAS_NUM_THREADS=10 MKL_NUM_THREADS=10
for M in 29 33; do timeout 3000 nice -n 5 /home/nathan/Source/venv-1326n/bin/python -u stage_mem.py $M >> stage_mem.log 2>&1; echo "M $M rc $?" >> stage_mem.log; done
echo done > stage_mem.rc
