#!/bin/zsh
# D = 4, even class, the largest grid the memory allows: seed at the published value
cd ~/wgridmodes; export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
L=$HOME/outgridmodes/I1335-grid/logs; P=solver/inner_conv/mode_scalar_grid.py
( ulimit -v 6300000; nice -n 10 ~/venv/bin/python -I $P modes 2 $HOME/ingrid/d4hm_D4.0000_M96.npz --Nx=30 --M=44 --beta=0.1 --dNx=2 --dM=4 --parity=even --shifts='-0.0203+0.547j' --nev=14 --all=1 --show=6 --stab=2e-2 --csv=$HOME/outgridmodes/I1335-grid/mode_scalar_grid_raw3.csv ) > $L/modes_2_D4_big.log 2>&1; echo "modes 2 D 4 big (Nx 30 M 44 beta 0.1) exit $?" >> $L/exit.log
