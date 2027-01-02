#!/bin/sh
# run_spec.sh: nonspherical_second.py spectrum on two pairs of grids into spec3/spectrum.csv, then the two controls
cd /Users/nathan/Source/out-sph4/r1 || exit 2
PY=/Users/nathan/Source/venv-1328s4/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
BG=$PWD/bg512/I1326-whole-d-dh170_at_s2_D4_M96_nq800.npz
S=/Users/nathan/Worktrees/choptuik-large-d/sph4/solver/newmath/nonspherical_second.py
mkdir -p spec3
for ctl in "test 2 drop" "vector 6 notwist"; do
  set -- $ctl
  nice -n 10 $PY $S spectrum $BG $2 $1_l$2_B28.csv --type=$1 --grids=100:0.04,120:0.04 --mutate=$3
  echo "control $ctl exit $?"
done
for g in 100:0.04,120:0.04 200:0.04,240:0.1; do for l in 2 3 4 5 6 7 8 10; do for t in test vector; do
  nice -n 10 $PY $S spectrum $BG $l ${t}_l${l}_B28.csv --type=$t --grids=$g --csv=spec3/spectrum.csv
  echo "$t $l $g exit $?"
done; done; done
date -u '+%Y-%m-%d %H:%M:%S end'
