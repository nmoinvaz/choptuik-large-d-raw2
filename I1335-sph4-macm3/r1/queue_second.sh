#!/bin/sh
# queue_second.sh: after queue_plant5, nonspherical_second.py spectrum for the test and vector fields, two Chebyshev grids each
cd /Users/nathan/Source/out-sph4/r1 || exit 2
/Users/nathan/.local/bin/wait-arriba log queue_plant5.log -p ' end$' --existing >/dev/null 2>&1 || exit 1
PY=/Users/nathan/Source/venv-1328s4/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
BG=$PWD/bg512/I1326-whole-d-dh170_at_s2_D4_M96_nq800.npz
S=/Users/nathan/Worktrees/choptuik-large-d/sph4/solver/newmath/nonspherical_second.py
mkdir -p spec
one() {
  type=$1; l=$2; tag=$3; shift 3
  nice -n 10 $PY $S spectrum $BG $l ${type}_l${l}_B28.csv --type=$type --grids=200:0.04,240:0.1 --csv=spec/$tag.csv "$@" > spec/$tag.log 2>&1
  echo "$tag exit $?"
  date -u '+%H:%M:%S'
}
for l in 2 8; do one test $l test_l$l; done
one test 2 test_l2_drop --mutate=drop
one vector 2 vector_l2
one vector 2 vector_l2_notwist --mutate=notwist
for l in 3 4 5 6 7 10; do one test $l test_l$l; done
for l in 3 4 5 6 7 8 10; do one vector $l vector_l$l; done
date -u '+%Y-%m-%d %H:%M:%S end'
