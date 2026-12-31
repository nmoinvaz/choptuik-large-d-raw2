#!/bin/bash
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python; R=/home/nathan/Source/out-sph2/r2
S=D3.731250000000008
nice -n 10 $PY nonspherical_second.py sample /home/nathan/Source/out-sph2/raw2in/I1335-waves2-surface/in/s2rt/$S.rts --out=$R/bg73 --nt=1024 --Nq=400 > $R/bg73/sample.log 2>&1
nice -n 10 $PY nonspherical_second.py sw bg $R/bg73/${S}_nq400.npz > $R/bg73/bgcheck.log 2>&1; echo "exit $?" >> $R/bg73/bgcheck.log
