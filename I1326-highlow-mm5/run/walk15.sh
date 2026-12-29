#!/bin/bash
# solution 15 down from D 53.9674 by the series at M 57, J 1300 (4 threads); states, walk.csv and acc_D* markers in walk15/
cd /Users/nathan/Source/out-highlow/series
export LADDER_THREADS=4 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 LOW_DX=0.0013
F=$(for D in 77_M57_J1000 64.6105_M57_J1000 58.7946_M57_J1700 53.9674_M57_J1700; do echo from/s15_D${D}_a0.0121713.txt; done | paste -sd, -)
nice -n 10 /Users/nathan/Source/venv-1326k/bin/python low_dx.py walk walk15 15 57 1300 0.0121713 48 43 39.5 36.6 34 32 --from=$F
echo "walk rc $? $(date -u +%H:%M)"; touch walk15/end
