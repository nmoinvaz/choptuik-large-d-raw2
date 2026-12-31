#!/bin/sh
# usage: run.sh PARALLEL OUTDIR "BG L [ring_waves options]" ...
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
n=$1; out=$2; shift 2
cd ~/Worktrees/choptuik-large-d/waves2/solver/newmath
mkdir -p $out
printf '%s\n' "$@" | xargs -P $n -I{} sh -c 'set -- {}; bg=$1; l=$2; shift 2; tag=$(basename $bg .npz)_l$l$(printf %s "$*" | grep -o "mutate=[a-z0-9]*" | sed s/mutate=/_/); nice -n 10 ~/Source/venv-i1326u/Scripts/python.exe ring_waves.py rates $bg $l --csv='"$out"'/$tag.csv "$@" > '"$out"'/$tag.log 2>&1; echo "exit $?" >> '"$out"'/$tag.log; grep -E "rank 1|^exit" '"$out"'/$tag.log | cut -c1-200'
date -u '+%H:%M:%S'
