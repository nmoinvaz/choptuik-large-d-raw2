#!/bin/sh
# run_sw.sh TAG BG.npz L [options of sw rates]: r1/TAG.csv and r1/TAG.log
PY=/Users/nathan/Source/venv-1328s4/bin/python
OUT=/Users/nathan/Source/out-sph4/r1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Worktrees/choptuik-large-d/sph4/solver/newmath || exit 2
tag=$1; bg=$2; l=$3; shift 3
date -u '+%Y-%m-%d %H:%M:%S start'
/usr/bin/time -l nice -n 10 $PY nonspherical_second.py sw rates "$bg" $l --refine=0 --csv="$OUT/$tag.csv" "$@"
echo "rates exit $?"
date -u '+%Y-%m-%d %H:%M:%S end'
