#!/bin/bash
cd /home/nathan/Source/out-i89box/partB/dN
export OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
nice -n 10 timeout 3000 /home/nathan/Source/venv-1326n/bin/python -u dN_vs_dims.py 30 60 /home/nathan/Source/out-farblock/f90r.pkl > dims_J30.log 2>&1
echo "rc $? $(date -u +%T)" >> dims.rc
