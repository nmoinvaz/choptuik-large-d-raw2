#!/bin/bash
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
R=/home/nathan/Source/out-sph2/r2
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
wait-arriba pid 2370834
for S in D5.031250000000006 D5.931250000000003 D3.731250000000008; do
  mkdir -p $R/s_$S
  for T in vector test; do for L in 2 3 4; do
    nice -n 10 /home/nathan/Source/venv-1326s5/bin/python vector_waves.py rates $R/bg5/${S}_nq400.npz $L --type=$T --csv=$R/s_$S/${T:0:3}_${S:0:5}_l$L.csv > $R/s_$S/${T:0:3}_${S:0:5}_l$L.log 2>&1
  done; done
done
