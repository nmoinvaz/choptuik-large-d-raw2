#!/bin/zsh
# l = 1 translation test at the production sizes of each D
cd ~/wgridmodes; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
L=$HOME/outgridmodes/I1335-grid/logs
tr() { f=$1; D=$2; Nx=$3; M=$4; B=$5; ( ulimit -v 4500000; nice -n 10 ~/venv/bin/python -I solver/inner_conv/mode_scalar_grid.py translation $HOME/ingrid/$f --Nx=$Nx --M=$M --beta=$B ) > $L/translation_D$D.log 2>&1; echo "translation D $D (Nx $Nx M $M beta $B) exit $?" >> $L/exit.log; }
tr up_D10.0000.npz 10 20 16 0.2
tr lift1231_D8.0000_M96.npz 8 20 20 0.2
tr lift1231_D6.0000_M96.npz 6 24 24 0.1
