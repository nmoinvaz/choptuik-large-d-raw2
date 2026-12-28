#!/bin/zsh
cd ~/wgridmodes; export OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
run() { st=$1; Nx=$2; M=$3; K=$4; B=$5; echo "== $st Nx $Nx M $M herm $K beta $B"; ( ulimit -v 5800000; nice -n 10 ~/venv/bin/python -I solver/inner_conv/mode_scalar_grid.py translation $st --Nx=$Nx --M=$M --herm=$K --beta=$B --tol=2e-3 ) 2>&1 | grep -v Warn | cut -c1-440; }
run ~/ingrid/d4hm_D4.0000_M96.npz 30 36 2 0.1
run ~/ingrid/d4hm_D4.0000_M96.npz 30 36 4 0.1
