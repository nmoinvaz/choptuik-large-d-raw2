#!/bin/zsh
cd ~/wgridmodes/solver/inner_conv
S=$HOME/outgridmodes/I1335-grid/ref
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
( ulimit -v 5500000; nice -n 10 ~/venv/bin/python mode_scalar.py translation 67.74217 --states=$S --J=46 --M=17 > $S/ms_translation_67.74217.log 2>&1 ); echo "translation exit $?" >> $S/ms_exit.log
( ulimit -v 5500000; nice -n 10 ~/venv/bin/python mode_scalar.py modes 2 67.74217 --states=$S --J=46 --M=17 --csv=$S/ms_modes_2_67.74217.csv > $S/ms_modes_2_67.74217.log 2>&1 ); echo "modes 2 exit $?" >> $S/ms_exit.log
