#!/bin/bash
# the misfit at each known solution's own half period, coarse grid c20
cd ~/Source/out-scan4
for k in 1 2 3 4 5 6; do
  nice -n 10 /home/nathan/Source/venv-1236/bin/python /home/nathan/Worktrees/choptuik-large-d/scan4/solver/newmath/period_scan4.py zero r1/s${k}_c20.txt --label s$k --grid c20 --dim 4 --kind zero --out r3 --csv r3/zero.csv
done
