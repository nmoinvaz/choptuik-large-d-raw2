#!/bin/bash
# first solves of solutions 11, 9, 8, 10 from their lowest series states, two layouts each
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; W="timeout 2400 nice -n 10 $HOME/Source/venv-1326k/bin/python tool5/log_chain.py solve"
{
for v in "11 25 89 s11_D25_M89_J1380_a0.0392" "9 20 81 s9_D20_M81_J1380_a0.0499" "8 20 73 s8_D20_M73_J980_a0.0509" "10 21 89 s10_D21_M89_J1520_a0.048"; do
  set -- $v; date -u +%H:%M:%S; $W st/$4.txt $2 $3:2x36+64:1.3:auto $3:2x28+52:1.3:auto --out=st/r$1 --it=12 --show --fine; echo "solution $1 at D $2: exit $?"
done
date -u +%H:%M:%S
} > logs/b51.log 2>&1
