#!/bin/bash
# follow_all.sh TAG D1,D2,... : the six rings of solution 5 from D 3.5 (tables in met and met10)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
O=/home/nathan/Source/out-ringfifth
cd /home/nathan/Worktrees/choptuik-large-d/ringfifth/solver/newmath
nice -n 10 /home/nathan/Source/venv-1326s5/bin/python ring_count.py flow --solution=5 --tables=$O/met,/home/nathan/Source/out-ringcount/met10 --Ds=$2 --seeds=3.5:0.001576965692:995.661657,3.5:0.00323880543:245.5773896,3.5:0.00385680896:495.3185044,3.5:0.004288895726:490.4919945,3.5:0.009947771994:244.0007308,3.5:0.01011635913:237.6192712 --out=$O/csv/rc5_all_$1.csv > $O/logs/rc5_all_$1.log 2>&1
echo done $1
