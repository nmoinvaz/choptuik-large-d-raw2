#!/bin/bash
# M 69 J 1300 at D 50.6788 and 58.7946 (2 threads)
cd /Users/nathan/Source/out-highlow/series
export LADDER_THREADS=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
P="nice -n 10 /Users/nathan/Source/venv-1326k/bin/python check.py"
$P checkM50 15 walk15/s15_D50.6788_M57_J1300_a0.0121713.txt 69 1300; echo "rc $? $(date -u +%H:%M)"
$P checkM58 15 from/s15_D58.7946_M57_J1700_a0.0121713.txt 69 1300; echo "rc $? $(date -u +%H:%M)"
echo "batch5 done $(date -u +%H:%M)"
