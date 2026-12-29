#!/bin/bash
# convergence of solution 15: J 1700 at D 48 (4 threads), then M 81 at D 53.9674
cd /Users/nathan/Source/out-highlow/series
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
P="nice -n 10 /Users/nathan/Source/venv-1326k/bin/python check.py"
LADDER_THREADS=4 $P checkJ48 15 walk15/s15_D48_M57_J1300_a0.0121713.txt 57 1700; echo "rc $? $(date -u +%H:%M)"
LADDER_THREADS=4 $P checkM81 15 checkM/s15_D53.9674_M69_J1300_a0.0121713.txt 81 1300; echo "rc $? $(date -u +%H:%M)"
echo "batch2 done $(date -u +%H:%M)"
