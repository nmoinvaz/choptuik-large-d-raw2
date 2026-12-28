#!/bin/bash
# usage: step1_second.sh tensor|vector
cd ~/wlowrot/solver/inner_conv; export OPENBLAS_NUM_THREADS=1
S=~/outlowrot/I1335-low/states; O=~/outlowrot/I1335-low; PY=~/venv/bin/python; prog=$1
for D in 10000 2002; do for l in 2 3; do
 ( ulimit -v 2500000; nice -n 10 $PY mode_$prog.py modes $l $D --states=$S --solution=second --csv=$O/s2_${prog}_${D}_${l}.csv ); echo "exit $? $prog second D=$D l=$l"
done; done
