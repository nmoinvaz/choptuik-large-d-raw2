#!/bin/bash
# first solves of solutions 7, 8, 9 at their lowest series state, the piece at the cone from 56 down to 40 points
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; W="timeout 1200 nice -n 10 $HOME/Source/venv-1326k/bin/python tool5/log_chain.py solve"
{
for v in "7 14.75 73 s7_D14.75_M73_J1500_a0.06 3x28+56" "8 19 73 s8_D19_M73_J1120_a0.0509 2x32+40" "8 19 73 s8_D19_M73_J1120_a0.0509 2x32+52" "7 14.75 73 s7_D14.75_M73_J1500_a0.06 3x28+44" "9 20 81 s9_D20_M81_J1380_a0.0499 2x32+40" "10 21 89 s10_D21_M89_J1520_a0.048 2x32+40"; do
  set -- $v; date -u +%H:%M:%S; $W st/$4.txt $2 $3:$5:1.3:auto --out=st/r$1 --it=12 --show --fine; echo "solution $1 at D $2, $5: exit $?"
done
date -u +%H:%M:%S
} > logs/b52.log 2>&1
