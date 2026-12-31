#!/bin/bash
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python; R=/home/nathan/Source/out-sph2/r2
IN=/home/nathan/Source/out-sph2/raw2in/I1335-waves2-surface/in/s2rt
S=D3.9312500000000083
nice -n 10 $PY nonspherical_second.py sample $IN/$S.rts --out=$R/bg39 --nt=512 --Nq=400 > $R/bg39/sample.log 2>&1
nice -n 10 $PY nonspherical_second.py sw bg $R/bg39/${S}_nq400.npz > $R/bg39/bgcheck.log 2>&1; echo "exit $?" >> $R/bg39/bgcheck.log
