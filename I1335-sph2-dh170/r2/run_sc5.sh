#!/bin/bash
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python; R=/home/nathan/Source/out-sph2/r2
for SL in D4.531250000000008:0.004 D4.731250000000007:0.005 D4.931250000000007:0.005; do
 S=${SL%%:*}; X=${SL##*:}
 for L in 3 4; do
  nice -n 10 $PY nonspherical_second.py sw rates $R/bg5/${S}_nq400.npz $L --refine=0 --B=14 --xmin=$X --dxi=0.02 --cfl=0.8 --checks=0 --csv=$R/s5/sc_${S:0:5}_l$L.csv > $R/s5/sc_${S:0:5}_l$L.log 2>&1
 done
done
