#!/bin/sh
# sampler controls: each must fail the background check
PY=/Users/nathan/Source/venv-1328s4/bin/python
OUT=/Users/nathan/Source/out-sph4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Worktrees/choptuik-large-d/sph4/solver/newmath || exit 2
S=$OUT/in/rts/I1326-whole-d-dh170_at_s2_D4_M96.rts
mkdir -p $OUT/r1/ctl_s
for M in p norm; do
  nice -n 10 $PY nonspherical_second.py sample $S --out=$OUT/r1/ctl_s --nt=512 --Nq=800 --mutate=$M
  nice -n 10 $PY nonspherical_second.py sw bg $OUT/r1/ctl_s/I1326-whole-d-dh170_at_s2_D4_M96_${M}_nq800.npz
  echo "mutate=$M bg exit $?"
done
date -u '+%Y-%m-%d %H:%M:%S end'
