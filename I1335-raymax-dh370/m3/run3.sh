#!/bin/bash
# all six D at 96 phases into one table (the tracked turns_collapse_matched.csv is a copy of its output)
cd /home/nathan/Worktrees/choptuik-large-d/raymax
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
M=/home/nathan/Source/out-raymax
B=$M/bg
nice -n 10 /home/nathan/Source/venv-1336dd/bin/python solver/newmath/turns_collapse.py matched \
  $B/lowDmac15_D3.4750_M160_nq400.npz $B/lowDmac15_D3.5000_M160_nq400.npz $B/lowDmac15_D3.5500_M160_nq400.npz \
  $B/lowDvh_D3.6000_M128_nq400.npz $B/highm15_D3.7000_M256_nq320.npz $B/lift1231_D3.8000_M160_nq320.npz \
  --halves=8 --nph=96 --out=$M/m3/matched_all96.csv > $M/m3/matched_all96.log 2>&1
echo "matched_all96 exit $?" >> $M/m3/done.txt
