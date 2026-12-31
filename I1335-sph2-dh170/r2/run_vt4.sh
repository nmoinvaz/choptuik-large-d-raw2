#!/bin/bash
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
R=/home/nathan/Source/out-sph2/r2
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
S=D4.731250000000007
T=$1
mkdir -p $R/s_$S
for L in 2 3; do
  nice -n 10 /home/nathan/Source/venv-1326s5/bin/python vector_waves.py rates $R/bg5/${S}_nq400.npz $L --type=$T --csv=$R/s_$S/${T:0:3}_${S:0:5}_l$L.csv > $R/s_$S/${T:0:3}_${S:0:5}_l$L.log 2>&1
done
