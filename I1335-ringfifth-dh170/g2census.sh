#!/bin/bash
# g2census.sh: second-grid tables of D 3.45, 3.507, 3.515 and the rings on them, seeded at the first grid's rings
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
O=/home/nathan/Source/out-ringfifth
cd /home/nathan/Worktrees/choptuik-large-d/ringfifth/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python
mkdir -p $O/met2
for D in 3.45 3.507 3.515; do
  [ -f $O/sol/w5_${D}_G2.txt ] && [ ! -f $O/met2/s5_${D}_G1.npz ] && nice -n 10 $PY flow_rings.py table $O/sol/w5_${D}_G2.txt $O/met2/s5_${D}_G1.npz --w0=-10 --nc=400 --bin=$O/flow_period_bin > $O/logs/table_${D}_G2.log 2>&1
done
S345=3.45:0.0030975:612.413,3.45:0.00388231:621.431,3.45:0.00111726:1258.3,3.45:0.00367309:331.43,3.45:0.00809794:305.05,3.45:0.00819695:299.22
nice -n 10 $PY ring_count.py flow --solution=5 --tables=$O/met2 --Ds=3.45 --seeds=$S345 --out=$O/csv/g2_rings_3.45.csv > $O/logs/g2_rings_3.45.log 2>&1
nice -n 10 $PY ring_count.py flow --solution=5 --tables=$O/met2 --Ds=3.507 --seeds=3.507:0.004284241:476.6045,3.507:0.004087454:479.0139 --out=$O/csv/g2_rings_3.507.csv > $O/logs/g2_rings_3.507.log 2>&1
nice -n 10 $PY ring_count.py net $O/met2/s5_3.515_G1.npz --solution=5 --D=3.515 --n=30 --xlo=0.0033 --xhi=0.0052 --plo=400 --pmax=560 --out=$O/csv/g2_win_m2_3.515.csv > $O/logs/g2_win_m2_3.515.log 2>&1
nice -n 10 $PY ring_count.py net $O/met2/s5_3.45_G1.npz --solution=5 --D=3.45 --n=30 --xlo=0.0015 --xhi=0.0055 --plo=550 --pmax=1800 --out=$O/csv/g2_net_win3_3.45.csv > $O/logs/g2_net_win3_3.45.log 2>&1
echo done g2census
