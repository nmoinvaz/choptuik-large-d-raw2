#!/bin/bash
cd /home/nathan/Source/out-i89box/partB/dN
export OMP_NUM_THREADS=10 OPENBLAS_NUM_THREADS=10
nice -n 10 timeout 5400 /home/nathan/Source/venv-1326n/bin/python -u dN_vs_M90.py > dN_vs_M90.log 2>&1
echo "rc $? $(date -u +%T)" >> dN90.rc
