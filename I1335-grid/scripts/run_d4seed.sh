#!/bin/zsh
cd ~/wgridmodes; export OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
L=$HOME/outgridmodes/I1335-grid/logs; P=solver/inner_conv/mode_scalar_grid.py
# published slow mode of D = 4: lam = -0.0203 + 0.547 i (kappa Delta = -0.07, omega Delta / 2 pi = 0.3); omega = 1.8236, so the odd class lists it as -0.0203 - 1.2766 i, the even class as -0.0203 + 0.547 i
( ulimit -v 5800000; nice -n 10 ~/venv/bin/python -I $P modes 2 $HOME/ingrid/d4hm_D4.0000_M96.npz --Nx=30 --M=36 --beta=0.1 --dNx=2 --dM=4 --parity=even --shifts='-0.0203+0.547j;-0.0203-0.547j' --nev=16 --stab=2e-2 ) > $L/modes_2_D4_seed_even.log 2>&1
( ulimit -v 5800000; nice -n 10 ~/venv/bin/python -I $P modes 2 $HOME/ingrid/d4hm_D4.0000_M96.npz --Nx=30 --M=36 --beta=0.1 --dNx=2 --dM=4 --parity=odd --shifts='-0.0203+1.2766j;-0.0203-1.2766j' --nev=16 --stab=2e-2 ) > $L/modes_2_D4_seed_odd.log 2>&1
