#!/bin/bash
# blends of neighboring solutions at the middle of their half periods, clock shifts of 0, 5, 10, 15 of 20 pieces
# usage: blends.sh K...   (pairs K, K+1)
cd ~/Source/out-scan4
H=(0 1.722726205 3.848154192 5.662486147 7.505759174 9.344150203 11.195258)
for k in "$@"; do
  n=$((k+1))
  h=$(python3 -c "print(f'{(${H[$k]}+${H[$n]})/2:.6f}')")
  nice -n 10 /home/nathan/Source/venv-1236/bin/python /home/nathan/Worktrees/choptuik-large-d/scan4/solver/newmath/period_scan4.py blend r1/s${k}_c20.txt --other r1/s${n}_c20.txt --h $h --w 0.5 --q 0 5 10 15 --label s${k}s${n} --grid c20 --dim 4 --out r4 --csv r4/blend.csv
done
