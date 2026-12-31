#!/bin/sh
# usage: sample_all.sh PARALLEL OUTDIR STATE...
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
n=$1; out=$2; shift 2
cd ~/Worktrees/choptuik-large-d/waves2/solver/newmath
mkdir -p $out
printf '%s\n' "$@" | xargs -P $n -I{} sh -c 'nice -n 10 ~/Source/venv-i1326u/Scripts/python.exe waves_higher.py sample {} --out='"$out"' > '"$out"'/$(basename {} .rts).log 2>&1; echo "exit $?" >> '"$out"'/$(basename {} .rts).log; tail -2 '"$out"'/$(basename {} .rts).log'
date -u '+%H:%M:%S'
