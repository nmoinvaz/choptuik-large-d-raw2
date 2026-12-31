#!/bin/bash
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python; R=/home/nathan/Source/out-sph2/r2
wait-arriba pid 2395512
S=D5.931250000000003
nice -n 10 $PY nonspherical_second.py sw rates $R/bg5/${S}_nq400.npz 4 --refine=0 --B=14 --xmin=0.01 --cfl=0.8 --checks=0 --csv=$R/s5/sc_D5.93_l4.csv > $R/s5/sc_D5.93_l4.log 2>&1
