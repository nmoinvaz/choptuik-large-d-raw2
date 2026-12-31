#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python
for S in D5.031250000000006 D5.931250000000003 D3.731250000000008; do
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 $PY nonspherical_second.py sample /home/nathan/Source/out-sph2/raw2in/I1335-waves2-surface/in/s2rt/$S.rts --out=/home/nathan/Source/out-sph2/r2/bg5 --nt=512 --Nq=400 > /home/nathan/Source/out-sph2/r2/sample_$S.log 2>&1
  nice -n 10 $PY scalar_waves.py bg /home/nathan/Source/out-sph2/r2/bg5/${S}_nq400.npz > /home/nathan/Source/out-sph2/r2/bgcheck_$S.log 2>&1
done
