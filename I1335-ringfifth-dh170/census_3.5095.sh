#!/bin/bash
# census_3.5095.sh: rings of pair 2 at D 3.5095, followed from D 3.507 and by a window net
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
O=/home/nathan/Source/out-ringfifth
./census.sh 3.5095 3.507 "3.507:0.004284241301:476.6044825,3.507:0.004087454351:479.0138577"
cd /home/nathan/Worktrees/choptuik-large-d/ringfifth/solver/newmath
nice -n 10 /home/nathan/Source/venv-1326s5/bin/python ring_count.py net $O/met/s5_3.5095_G1.npz --solution=5 --D=3.5095 --n=30 --xlo=0.0033 --xhi=0.0052 --plo=400 --pmax=560 --out=$O/csv/win_m2_3.5095.csv > $O/logs/win_m2_3.5095.log 2>&1
echo done census3.5095
