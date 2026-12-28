#!/bin/zsh
cd ~/wgridmodes; export OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
L=$HOME/outgridmodes/I1335-grid/logs
tr() { f=$1; D=$2; Nx=$3; M=$4; B=$5; ( ulimit -v 5800000; nice -n 10 ~/venv/bin/python -I solver/inner_conv/mode_scalar_grid.py translation $HOME/ingrid/$f --Nx=$Nx --M=$M --beta=$B --tol=2e-3 ) > $L/translation_D$D.log 2>&1; echo "translation D $D (Nx $Nx M $M beta $B tol 2e-3) exit $?" >> $L/exit.log; }
tr lift1231_D5.0000_M96.npz 5 26 28 0.1
tr d4hm_D4.0000_M96.npz 4 30 36 0.1
