#!/bin/bash
# usage: step1.sh tensor|vector
cd ~/wlowrot/solver/inner_conv
S=~/outlowrot/I1335-low/states; O=~/outlowrot/I1335-low; PY=~/venv/bin/python; prog=$1
for D in 150 100 70; do for l in 2 3 4 6; do
 for sz in "" "--J=38 --M=13"; do
  ( export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; ulimit -v 2500000; nice -n 10 $PY mode_$prog.py modes $l $D --states=$S $sz --csv=$O/s1_${prog}_${D}_${l}_${sz// /}.csv ) ; echo "exit $? $prog D=$D l=$l $sz"
 done; done; done
