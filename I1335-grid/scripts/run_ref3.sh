#!/bin/zsh
cd ~/wgridmodes/solver/inner_conv
S=$HOME/outgridmodes/I1335-grid/ref
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
for D in 67.74217 60.0056 55.0; do
  ( ulimit -v 5000000; nice -n 10 ~/venv/bin/python mode_scalar.py modes 3 $D --states=$S --J=46 --M=17 --csv=$S/ms_modes_3_$D.csv > $S/ms_modes_3_$D.log 2>&1 ); echo "modes 3 $D exit $?" >> $S/ms_exit.log
done
