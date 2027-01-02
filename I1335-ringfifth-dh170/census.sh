#!/bin/bash
# census.sh D PREVD "SEEDS"  table of w5_D_G1, then follow the rings from PREVD
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
O=/home/nathan/Source/out-ringfifth
cd /home/nathan/Worktrees/choptuik-large-d/ringfifth/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python
$PY flow_rings.py table $O/sol/w5_$1_G1.txt $O/met/s5_$1_G1.npz --w0=-10 --nc=400 --bin=$O/flow_period_bin > $O/logs/table_$1_G1.log 2>&1
nice -n 10 $PY ring_count.py flow --solution=5 --tables=$O/met --Ds=$2,$1 --seeds=$3 --out=$O/csv/rc5_follow_$1.csv > $O/logs/rc5_follow_$1.log 2>&1
echo done $1
