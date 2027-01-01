#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/i1326-delay
PY=/home/nathan/Source/venv-1326k/bin/python; T=/home/nathan/Source/out-shellD/tab
for c in "family" "events --tab=$T" "ray --tab=$T" "iso"; do
  n=${c%% *}
  echo "== $c $(date -u '+%H:%M')"; nice -n 10 $PY solver/newmath/delay_core.py $c > /home/nathan/Source/out-delay/ev/$n.log 2>&1; echo "exit $?"
done
echo ALLDONE $(date -u '+%H:%M')
