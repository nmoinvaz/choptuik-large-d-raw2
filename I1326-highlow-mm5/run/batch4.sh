#!/bin/bash
# convergence in M (4 threads): M 69 J 1300 at D 48, then M 81 J 1300 at D 53.9674
cd /Users/nathan/Source/out-highlow/series
export LADDER_THREADS=4 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
P="nice -n 10 /Users/nathan/Source/venv-1326k/bin/python check.py"
$P checkM48 15 walk15/s15_D48_M57_J1300_a0.0121713.txt 69 1300; echo "rc $? $(date -u +%H:%M)"
$P checkM81 15 checkM/s15_D53.9674_M69_J1300_a0.0121713.txt 81 1300; echo "rc $? $(date -u +%H:%M)"
echo "batch4 done $(date -u +%H:%M)"
