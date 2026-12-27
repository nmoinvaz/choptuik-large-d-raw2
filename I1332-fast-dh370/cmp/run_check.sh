#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/wip-i1332-fast/solver/cauchy
export OUTER_FAST=$PWD/outer_fast/target/release/outerfast OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for m in "" delta half sign fast; do
  t=${m:-none}
  opt=""; [ -n "$m" ] && opt="--mutate=$m"
  { date -u '+start %F %H:%M'; echo "outer_patch.py check --fast $opt"; nice -n 10 /home/nathan/Source/venv-1326k/bin/python outer_patch.py check --fast $opt; echo "exit $?"; date -u '+end %F %H:%M'; } > /home/nathan/Source/out-1332fast/cmp/check_fast_$t.log 2>&1
done
