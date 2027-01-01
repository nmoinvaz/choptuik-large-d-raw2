#!/bin/sh
# queue_wh.sh: after the plant runs, the test field at D 4 by waves_higher.py sample and ring_waves.py (l = 2, 4, 8)
cd /Users/nathan/Source/out-sph4/r1 || exit 2
/Users/nathan/.local/bin/wait-arriba log queue_plant3.log -p ' end$' --existing >/dev/null 2>&1 || exit 1
PY=/Users/nathan/Source/venv-1328s4/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
SM=/Users/nathan/Worktrees/choptuik-large-d/sph4/solver/newmath
(cd $SM && nice -n 10 $PY waves_higher.py sample /Users/nathan/Source/out-sph4/in/rts/I1326-whole-d-dh170_at_s2_D4_M96.rts --out=/Users/nathan/Source/out-sph4/r1/wh) > wh_sample.log 2>&1
echo "sample exit $?" >> wh_exits.log
BG=$(ls wh/*.npz | head -n 1)
for l in 2 4 8; do
  (cd $SM && nice -n 10 $PY ring_waves.py rates /Users/nathan/Source/out-sph4/r1/$BG $l --xmin=0.001 --cfl=0.2 --csv=/Users/nathan/Source/out-sph4/r1/wh_l$l.csv) > wh_l$l.log 2>&1
  echo "rates l $l exit $?" >> wh_exits.log
done
date -u '+%Y-%m-%d %H:%M:%S end'
