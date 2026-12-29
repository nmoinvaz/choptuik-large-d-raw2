#!/bin/bash
# M 81 J 1300 at D 48 (4 threads), after batch4 has ended
cd /Users/nathan/Source/out-highlow/series
export LADDER_THREADS=4 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
wait-arriba log --pattern "batch4 done" batch4.log --timeout 4h || exit 1
nice -n 10 /Users/nathan/Source/venv-1326k/bin/python check.py checkM81b 15 checkM48/s15_D48_M69_J1300_a0.0121713.txt 81 1300; echo "rc $? $(date -u +%H:%M)"
echo "batch6 done $(date -u +%H:%M)"
