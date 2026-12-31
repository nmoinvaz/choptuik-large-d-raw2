#!/bin/bash
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python; R=/home/nathan/Source/out-sph2/r2
S=$1
nice -n 10 $PY nonspherical_second.py sample /home/nathan/Source/out-sph2/raw2in/I1335-waves2-surface/in/s2rt/$S.rts --out=$R/bg5 --nt=512 --Nq=400 > $R/sample_$S.log 2>&1
nice -n 10 $PY nonspherical_second.py sw bg $R/bg5/${S}_nq400.npz > $R/bgcheck_$S.log 2>&1
nice -n 10 $PY nonspherical_second.py sw rates $R/bg5/${S}_nq400.npz 2 --refine=0 --B=14 --xmin=0.005 --dxi=0.02 --cfl=0.8 --checks=0 --csv=$R/s5/sc_${S:0:5}_l2.csv > $R/s5/sc_${S:0:5}_l2.log 2>&1
