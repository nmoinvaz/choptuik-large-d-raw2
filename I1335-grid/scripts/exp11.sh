#!/bin/zsh
cd ~/wgridmodes; export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
run() { st=$1; Nx=$2; M=$3; K=$4; B=$5; echo "== $st Nx $Nx M $M herm $K beta $B"; ( ulimit -v 5500000; nice -n 10 ~/venv/bin/python -I solver/inner_conv/mode_scalar_grid.py translation $st --Nx=$Nx --M=$M --herm=$K --beta=$B ) 2>&1 | grep -v Warn | cut -c1-440; }
run ~/ingrid/lift1231_D8.0000_M96.npz 20 16 0 0.2
run ~/ingrid/lift1231_D6.0000_M96.npz 22 20 0 0.2
run ~/ingrid/lift1231_D5.0000_M96.npz 24 20 0 0.1
run ~/ingrid/d4hm_D4.0000_M96.npz 28 24 0 0.1
