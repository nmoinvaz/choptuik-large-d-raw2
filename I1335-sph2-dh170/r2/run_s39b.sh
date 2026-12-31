#!/bin/bash
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python; R=/home/nathan/Source/out-sph2/r2
L=$1; X=$2; C=$3; T=$4
nice -n 10 $PY nonspherical_second.py sw rates $R/bg39b/D3.9312500000000083_nq800.npz $L --refine=0 --B=14 --xmin=$X --dxi=0.02 --cfl=0.8 --checks=$C --csv=$R/s39/sc_l${L}_${T}.csv > $R/s39/sc_l${L}_${T}.log 2>&1
echo "exit $?" >> $R/s39/sc_l${L}_${T}.log
