#!/bin/bash
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python; R=/home/nathan/Source/out-sph2/r2
S=$1; L=$2; X=$3; T=$4
nice -n 10 $PY nonspherical_second.py sw rates $R/bg5/${S}_nq400.npz $L --refine=0 --B=14 --xmin=$X --dxi=0.02 --cfl=0.8 --checks=1 --csv=$R/s5c/sc_${T}_l$L.csv > $R/s5c/sc_${T}_l$L.log 2>&1
echo "exit $?" >> $R/s5c/sc_${T}_l$L.log
