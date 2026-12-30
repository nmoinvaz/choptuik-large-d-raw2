#!/bin/bash
# step1.sh ROUND BASE LO HI CONE: one fixed-cone bisection for each numerics variant, one after the other, 4 processes
cd /home/nathan/Source/out-cutpick || exit 1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
R=$1; B=$2; LO=$3; HI=$4; CONE=$5; mkdir -p $R
P="nice -n 10 /home/nathan/Source/venv-1326k/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py"
for v in "J=80 c=.25 d=.05" "J=60 c=.25 d=.05" "J=100 c=.25 d=.05" "J=80 c=.125 d=.05" "J=80 c=.25 d=.025" "J=80 c=.25 d=.1"; do
  t=$(echo $v | tr -d ' =.' ); a=""; for kv in $v; do a="$a --${kv}"; done
  $P fix $B $LO $HI --in=/home/nathan/Source/out-cutpick/in/cone --cone=$CONE --floor=1 --procs=4 $a 2>&1 | grep -v Warn > $R/${B%.txt}_$t.log
  echo "$t rc $? $(date -u +%H:%M)" >> $R/done.log
done
echo "ended $(date -u +%H:%M)" > $R/end
