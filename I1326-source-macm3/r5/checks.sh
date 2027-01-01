#!/bin/sh
R=/Users/nathan/Source/out-source/r5
cd /Users/nathan/Worktrees/choptuik-large-d/source/solver/inner_conv || exit 1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 R
printf '%s\n' plain check flow center turn phase noshift odd nologs exponent quad figure | xargs -n 1 -P 3 sh -c '
  case $0 in plain) a= ;; check) a=--check ;; *) a="--check --mutate=$0" ;; esac
  /Users/nathan/Source/venv-1328s4/bin/python source_inner.py $a > "$R/$0.log" 2>&1
  echo "$0 exit $?" >> "$R/exits.txt"'
git diff --quiet -- data/source_inner.csv && echo "csv same as committed" >> $R/exits.txt
echo done >> $R/exits.txt
