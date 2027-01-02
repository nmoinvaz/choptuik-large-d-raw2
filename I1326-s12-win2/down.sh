#!/bin/sh
# series starts at D 23, 22, 21, 20, each predictor taking the states before it
cd D:/Worktrees/choptuik-large-d/s12/solver/inner_conv || exit 1
O=C:/Users/nathan/Source/out-s12
export LADDER=$O/target/release/ladder.exe OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 THREADS=8
seed() { ls $O/walk12/states/s12_D"$1"_M97_J"$2"_a*.txt | head -1; }
SEEDS="$(seed 25 1600):25,$(seed 24.5 1700):24.5,$(seed 24 1800):24"
for step in "23 2000 1600" "22 2200 1700" "21 2400 1800" "20 2600 1900"; do
  set -- $step
  out=$(D:/choptuik-lowd28/venv/Scripts/python.exe -u s12_walk.py start $O/walk12 $1 --inf=$O/walk12/s12_Dinf_M57_J120.txt --seed=$SEEDS --J=$2 --cut=$3 | tr -d '\r')
  code=$?
  echo "$out" >> $O/walk12.log
  echo "exit D$1 $code" >> $O/walk12.log
  off=$(echo "$out" | grep -oE "off prediction [0-9.e+-]+" | awk '{print $3}')
  awk -v v="$off" 'BEGIN { if (v == "" || v > 1e-3 || v < -1e-3) exit 1 }' || { echo "stopped at D $1: off prediction '$off'" >> $O/walk12.log; exit 1; }
  SEEDS="$SEEDS,$(seed $1 $2):$1"
done
echo "exit down" >> $O/walk12.log
