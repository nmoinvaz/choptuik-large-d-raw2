#!/bin/bash
# the second solves of solution 15 (2 threads): M 69 at D 53.9674, then J 1700 at each D the walk accepts, then M 69 at D 39.5
cd /Users/nathan/Source/out-highlow/series
export LADDER_THREADS=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
P="nice -n 10 /Users/nathan/Source/venv-1326k/bin/python check.py"
$P checkM 15 from/s15_D53.9674_M57_J1700_a0.0121713.txt 69 1300; echo "rc $? $(date -u +%H:%M)"
[ -e from/STOP ] && { mkdir -p walk15; cp from/STOP walk15/STOP; exit 1; }
for D in 48 43 39.5 36.6 34 32; do
  wait-arriba file walk15/acc_D$D || exit 2
  $P checkJ 15 "$(cat walk15/acc_D$D)" 57 1700; echo "rc $? $(date -u +%H:%M)"
  [ -e walk15/STOP ] && exit 1
  if [ $D = 39.5 ]; then $P checkM 15 "$(cat walk15/acc_D$D)" 69 1300; echo "rc $? $(date -u +%H:%M)"; [ -e walk15/STOP ] && exit 1; fi
done
echo "checks done $(date -u +%H:%M)"
