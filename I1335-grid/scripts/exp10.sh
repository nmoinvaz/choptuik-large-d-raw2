#!/bin/zsh
cd ~/wgridmodes; export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
run() { st=$1; Nx=$2; M=$3; K=$4; B=$5; echo "== $st Nx $Nx M $M herm $K beta $B"; ( ulimit -v 5500000; nice -n 10 ~/venv/bin/python -I solver/inner_conv/mode_scalar_grid.py translation $st --Nx=$Nx --M=$M --herm=$K --beta=$B ) 2>&1 | grep -v Warn | cut -c1-440; }
run ~/ingrid/up_D10.0000.npz 20 16 9 0
run ~/ingrid/up_D10.0000.npz 20 16 9 0.5
run ~/ingrid/lift1231_D8.0000_M96.npz 20 20 9 0.2
run ~/ingrid/lift1231_D6.0000_M96.npz 22 24 9 0.1
run ~/ingrid/lift1231_D5.0000_M96.npz 24 24 9 0.1
