#!/bin/bash
cd /home/nathan/Source/choptuik-large-d
PY=/home/nathan/Source/venv-1326s5/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/sizeterm/solver/newmath/size_term.py
O=/home/nathan/Source/out-sizeterm/r2
for m in none quad drop2 coupling q; do
  a=""; [ $m != none ] && a="--mutate=$m"
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 $PY $S check $a > $O/check_$m.log 2>&1
  echo "$m exit $?" >> $O/exits.log
done
echo done >> $O/exits.log
