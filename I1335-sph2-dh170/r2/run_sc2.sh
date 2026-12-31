#!/bin/bash
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python; R=/home/nathan/Source/out-sph2/r2
wait-arriba pid 2391963
for S in D5.431250000000005 D4.531250000000008 D5.731250000000004; do
  wait-arriba file $R/bgcheck_$S.log --timeout 3000s
  sleep 20
  nice -n 10 $PY nonspherical_second.py sw rates $R/bg5/${S}_nq400.npz 2 --refine=0 --B=14 --xmin=0.01 --cfl=0.8 --csv=$R/s5/sc_${S:0:5}_l2.csv > $R/s5/sc_${S:0:5}_l2.log 2>&1
done
