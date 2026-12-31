#!/bin/bash
# usage: run_scalar2.sh BG.npz L TAG XMIN [B]
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph3/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python; R=/home/nathan/Source/out-sph3/r2
B=${5:-14}; mkdir -p $R/s2
nice -n 10 $PY nonspherical_second.py sw rates $1 $2 --refine=0 --B=$B --xmin=$4 --dxi=0.02 --cfl=0.8 --checks=0 --csv=$R/s2/sc_$3_l$2.csv > $R/s2/sc_$3_l$2.log 2>&1
echo "exit $?" >> $R/s2/sc_$3_l$2.log
