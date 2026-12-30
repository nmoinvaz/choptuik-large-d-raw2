#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/raymax
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1336dd/bin/python
M=/home/nathan/Source/out-raymax
wait-arriba proc --full "n4/pring4.sh" --timeout 120m
for D in 3.5000 3.6000 3.8000 3.7000 3.5500 3.4750; do
  B=$(ls $M/bg/*_D${D}_*.npz | head -1)
  nice -n 10 $PY solver/newmath/turns_collapse.py matched $B --halves=8 --nph=24 --out=$M/m3/matched_$D.csv > $M/m3/matched_$D.log 2>&1
  echo "matched $D exit $?" >> $M/m3/done.txt
done
