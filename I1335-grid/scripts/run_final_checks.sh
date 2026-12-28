#!/bin/zsh
# the passing tests again with the committed code
cd ~/wgridmodes; export OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
L=$HOME/outgridmodes/I1335-grid/logs; P=solver/inner_conv/mode_scalar_grid.py; S=$HOME/ingrid
run() { name=$1; shift; ( ulimit -v 5000000; nice -n 10 ~/venv/bin/python -I $P "$@" ) > $L/final_$name.log 2>&1; echo "final_$name exit $?" >> $L/exit.log; }
run flat flat
run flat_angular flat --mutate=angular
run bgcheck_D10 bgcheck $S/up_D10.0000.npz --Nx=24 --beta=0.2
run bgcheck_D10_norm bgcheck $S/up_D10.0000.npz --Nx=24 --beta=0.2 --mutate=norm
run translation_D8 translation $S/lift1231_D8.0000_M96.npz --Nx=20 --M=20 --beta=0.2
run translation_D8_coupling translation $S/lift1231_D8.0000_M96.npz --Nx=20 --M=20 --beta=0.2 --mutate=coupling
run translation_D8_gauge translation $S/lift1231_D8.0000_M96.npz --Nx=20 --M=20 --beta=0.2 --mutate=gauge
run translation_D8_norm translation $S/lift1231_D8.0000_M96.npz --Nx=20 --M=20 --beta=0.2 --mutate=norm
