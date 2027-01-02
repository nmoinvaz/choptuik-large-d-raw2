#!/bin/sh
# the series states of D 21 to 25 on the chain's grid, the light cone stepped, one low-priority thread each
cd D:/Worktrees/choptuik-large-d/s12/solver/inner_conv || exit 1
O=C:/Users/nathan/Source/out-s12
export PYTHONPATH=$O/shim OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
for s in "21 2400" "22 2200" "23 2000" "24 1800" "24.5 1700" "25 1600"; do
  set -- $s
  G=$(ls $O/walk12/states/s12_D"$1"_M97_J"$2"_a*.txt | head -1)
  ( D:/choptuik-lowd28/venv/Scripts/python.exe -u s12_walk.py grid $G $1 105:2x56+106:1.6:auto:n1:0.2 $O/chain/grid/s$1.npz --cone=25 > $O/chain/grid/s$1.log 2>&1; echo "exit $?" >> $O/chain/grid/s$1.log ) &
done
wait
for s in 21 22 23 24 24.5 25; do echo "== $s"; grep -E "step 24|period|^exit|Error" $O/chain/grid/s$s.log; done
