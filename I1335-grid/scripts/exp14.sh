#!/bin/zsh
cd ~/wgridmodes; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
run() { st=$1; Nx=$2; M=$3; K=$4; B=$5; echo "== $st Nx $Nx M $M herm $K beta $B"; ( ulimit -v 4000000; nice -n 10 ~/venv/bin/python -I solver/inner_conv/mode_scalar_grid.py translation $st --Nx=$Nx --M=$M --herm=$K --beta=$B ) 2>&1 | grep -v Warn | cut -c1-440; }
run ~/ingrid/bench_D30.0688_M32.npz 12 24 0 0.5
run ~/ingrid/bench_D30.0688_M32.npz 16 24 0 0.5
run ~/ingrid/bench_D30.0688_M32.npz 10 24 0 0
