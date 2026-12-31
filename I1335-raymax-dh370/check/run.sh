#!/bin/bash
cd ~/Source/out-raymax-rev; export OPENBLAS_NUM_THREADS=1; B=~/Source/out-raymax/bg; P="nice -n 10 $HOME/Source/venv-1326k/bin/python -B ray_indep.py"
$P $B/d4hm15_D4.0000_M192_nq240.npz > d4.log 2>&1 & $P $B/lowDvh_D3.6000_M128_nq400.npz > d36.log 2>&1 & $P $B/lowDmac15_D3.4750_M160_nq400.npz > d3475.log 2>&1 & $P $B/lift1231_D5.0000_M128_nq240.npz > d5.log 2>&1 & $P $B/d4hm15_D4.0000_M192_nq240.npz --mutate=at > d4_mut.log 2>&1 & wait; date -u +%H:%M > end
