#!/bin/bash
# dN_D.py for the D given as arguments, 4 threads each, in parallel
cd /home/nathan/Source/out-i89box/partE/dn
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4
for D in "$@"; do
  ( timeout 5400 nice -n 5 /home/nathan/Source/venv-1326n/bin/python -u dN_D.py f_D$D.pkl 41 dN_D$D.json > dN_D$D.log 2>&1; echo "D $D rc $?" >> dN_D.rc ) &
done
wait
