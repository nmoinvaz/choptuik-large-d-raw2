#!/bin/bash
# the control of check.py on a short state (plain, then --mutate=shift), then J 1700 at M 69, D 53.9674 (2 threads)
cd /Users/nathan/Source/out-highlow/series
export LADDER_THREADS=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
P="nice -n 10 /Users/nathan/Source/venv-1326k/bin/python check.py"
F=$(ls mut/from/s15_D118.216_M57_J320_a*[0-9].txt)
$P mut 15 $F 57 320; echo "rc $? $(date -u +%H:%M)"
$P mut 15 $F 57 320 --mutate=shift; echo "rc $? $(date -u +%H:%M)"
$P checkMJ 15 checkM/s15_D53.9674_M69_J1300_a0.0121713.txt 69 1700; echo "rc $? $(date -u +%H:%M)"
echo "batch3 done $(date -u +%H:%M)"
