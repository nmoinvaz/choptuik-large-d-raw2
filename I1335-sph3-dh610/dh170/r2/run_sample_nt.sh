#!/bin/bash
# usage: run_sample_nt.sh STATE.rts NAME NT
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph3/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python; R=/home/nathan/Source/out-sph3/r2
mkdir -p $R/bg/$2
nice -n 10 $PY nonspherical_second.py sample $1 --out=$R/bg/$2 --nt=$3 --Nq=2400 > $R/sample_$2.log 2>&1
nice -n 10 $PY nonspherical_second.py sw bg $R/bg/$2/*_nq2400.npz > $R/bgcheck_$2.log 2>&1
echo "exit $?" >> $R/bgcheck_$2.log
