#!/bin/sh
cd D:/Worktrees/choptuik-large-d/s12/solver/inner_conv || exit 1
O=C:/Users/nathan/Source/out-s12
export LADDER=$O/target/release/ladder.exe OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 THREADS=6
seed() { ls $O/walk12/states/s12_D"$1"_M97_J"$2"_a*.txt | head -1; }
SEEDS="$(seed 24 1800):24,$(seed 23 2000):23,$(seed 22 2200):22,$(seed 21 2400):21"
D:/choptuik-lowd28/venv/Scripts/python.exe -u s12_walk.py start $O/walk12 20 --inf=$O/walk12/s12_Dinf_M57_J120.txt --seed=$SEEDS --J=3400 --cut=1900 --f64=0 >> $O/walk12.log 2>&1
echo "exit D20c $?" >> $O/walk12.log
