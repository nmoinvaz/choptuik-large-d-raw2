#!/bin/zsh
# the l = 1 test at D where the grid fails (documented failures)
cd ~/wgridmodes; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
L=$HOME/outgridmodes/I1335-grid/logs
tr() { f=$1; D=$2; Nx=$3; M=$4; B=$5; ( ulimit -v 4000000; nice -n 10 ~/venv/bin/python -I solver/inner_conv/mode_scalar_grid.py translation $HOME/ingrid/$f --Nx=$Nx --M=$M --beta=$B ) > $L/translation_D${D}_Nx$Nx.log 2>&1; echo "translation D $D (Nx $Nx M $M beta $B) exit $? (expected 1)" >> $L/exit.log; }
tr bench_D30.0688_M32.npz 30.07 16 24 0.5
tr bench_D30.0688_M32.npz 30.07 12 24 0.5
tr up70_D67.7422.npz 67.74 8 16 0.7
tr up70_D67.7422.npz 67.74 6 16 0.7
