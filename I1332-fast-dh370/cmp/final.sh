#!/bin/bash
# usage: final.sh check MUTATION|none | compare CASE [--mutate=fast]; logs cmp/final/NAME.log, on the final release binary
cd /home/nathan/Worktrees/choptuik-large-d/wip-i1332-fast/solver/cauchy
export OUTER_FAST=$PWD/outer_fast/target/release/outerfast OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 OUTER_CONE=/home/nathan/Source/out-1332g/data/cone_data.csv
PY=/home/nathan/Source/venv-1326k/bin/python
O=/home/nathan/Source/out-1332fast/cmp/final
if [ "$1" = check ]; then
  opt=""; [ "$2" != none ] && opt="--mutate=$2"
  { date -u '+start %F %H:%M'; echo "outer_patch.py check --fast $opt"; nice -n 10 $PY outer_patch.py check --fast $opt; echo "exit $?"; date -u '+end %F %H:%M'; } > $O/check_$2.log 2>&1
else
  shift; c=A; opt="${2}"
  { date -u '+start %F %H:%M'; echo "outer_patch.py compare A-options --fast $opt"; nice -n 10 $PY outer_patch.py compare 4:64 --bits=483 --J=53 --Jc=240 --tol=1e-60 --s0=0.12 --send=12 --fast $opt; echo "exit $?"; date -u '+end %F %H:%M'; } > $O/compare_A${opt:+_${opt#--mutate=}}.log 2>&1
fi
