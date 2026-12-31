#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python; R=/home/nathan/Source/out-sph2/r2
S=/home/nathan/Source/out-sph2/raw2in/I1335-waves2-surface/in/s2rt/D5.031250000000006.rts
for M in p norm; do
  nice -n 10 $PY nonspherical_second.py sample $S --out=$R/ctl_s --nt=512 --Nq=400 --mutate=$M > $R/ctl_s/sample_$M.log 2>&1
  nice -n 10 $PY nonspherical_second.py sw bg $R/ctl_s/D5.031250000000006_${M}_nq400.npz > $R/ctl_s/bg_$M.log 2>&1
  echo "mutate=$M bg exit $?" >> $R/ctl_s/exits.txt
done
