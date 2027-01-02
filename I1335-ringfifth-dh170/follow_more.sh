#!/bin/bash
# follow_more.sh: the four rings of pairs 0 and 1 of solution 5 from D 3.533 down to 3.515 and 3.507
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
O=/home/nathan/Source/out-ringfifth
cd /home/nathan/Worktrees/choptuik-large-d/ringfifth/solver/newmath
nice -n 10 /home/nathan/Source/venv-1326s5/bin/python ring_count.py flow --solution=5 --tables=$O/met,/home/nathan/Source/out-ringcount/met10 --Ds=3.533,3.515,3.5095,3.507 --seeds=3.533:0.001951430625:827.7957741,3.533:0.002983724651:238.9333179,3.533:0.01134521784:212.3117468,3.533:0.01157795026:205.6321551 --out=$O/csv/rc5_pairs01_3.507.csv > $O/logs/rc5_pairs01_3.507.log 2>&1
echo done more
