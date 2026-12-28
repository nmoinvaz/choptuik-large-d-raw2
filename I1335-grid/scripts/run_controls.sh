#!/bin/zsh
# controls that must fail (exit 1) and the passing runs they are compared with
cd ~/wgridmodes; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
L=$HOME/outgridmodes/I1335-grid/logs; P=solver/inner_conv/mode_scalar_grid.py; S=$HOME/ingrid
run() { name=$1; shift; ( ulimit -v 4500000; nice -n 10 ~/venv/bin/python -I $P "$@" ) > $L/$name.log 2>&1; echo "$name exit $?" >> $L/exit.log; }
run flat flat
run flat_angular flat --mutate=angular
run bgcheck_D10 bgcheck $S/up_D10.0000.npz --Nx=24 --beta=0.2
run bgcheck_D10_norm bgcheck $S/up_D10.0000.npz --Nx=24 --beta=0.2 --mutate=norm
run bgcheck_D4 bgcheck $S/d4hm_D4.0000_M96.npz --Nx=30 --beta=0.1
run bgcheck_D4_norm bgcheck $S/d4hm_D4.0000_M96.npz --Nx=30 --beta=0.1 --mutate=norm
run translation_D8_coupling translation $S/lift1231_D8.0000_M96.npz --Nx=20 --M=16 --beta=0.2 --mutate=coupling
run translation_D8_gauge translation $S/lift1231_D8.0000_M96.npz --Nx=20 --M=16 --beta=0.2 --mutate=gauge
run translation_D8_norm translation $S/lift1231_D8.0000_M96.npz --Nx=20 --M=16 --beta=0.2 --mutate=norm
