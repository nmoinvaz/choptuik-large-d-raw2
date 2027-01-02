#!/bin/bash
# census_all.sh: tables of D 3.46 and 3.45, the six rings of solution 5 from D 3.5 down to 3.45, pair 2 from 3.46, then the nets at 3.45
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
O=/home/nathan/Source/out-ringfifth
cd /home/nathan/Worktrees/choptuik-large-d/ringfifth/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python
[ -f $O/met/s5_3.46_G1.npz ] || $PY flow_rings.py table $O/sol/w5_3.46_G1.txt $O/met/s5_3.46_G1.npz --w0=-10 --nc=400 --bin=$O/flow_period_bin > $O/logs/table_3.46_G1.log 2>&1
$PY flow_rings.py table $O/sol/w5_3.45_G1.txt $O/met/s5_3.45_G1.npz --w0=-10 --nc=400 --bin=$O/flow_period_bin > $O/logs/table_3.45_G1.log 2>&1
nice -n 10 $PY ring_count.py flow --solution=5 --tables=$O/met --Ds=3.46,3.45 --seeds=3.46:0.00320631:586.7,3.46:0.00398415:590.9 --out=$O/csv/rc5_follow_3.45.csv > $O/logs/rc5_follow_3.45.log 2>&1
$O/follow_all.sh b 3.5,3.49,3.48,3.47,3.46,3.45
nice -n 10 $PY ring_count.py net $O/met/s5_3.45_G1.npz --solution=5 --D=3.45 --n=60 --out=$O/csv/net_wide_3.45.csv > $O/logs/net_wide_3.45.log 2>&1
nice -n 10 $PY ring_count.py net $O/met/s5_3.45_G1.npz --solution=5 --D=3.45 --n=30 --xlo=0.0015 --xhi=0.0055 --plo=550 --pmax=1800 --out=$O/csv/net_win3_3.45.csv > $O/logs/net_win3_3.45.log 2>&1
echo done
