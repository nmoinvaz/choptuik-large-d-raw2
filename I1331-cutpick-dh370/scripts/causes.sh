#!/bin/bash
# causes.sh ROUND: the six single dd runs at the tuned strength of r4 (cone2); each log is ROUND/TAG.log
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; mkdir -p $R
P=5.1298730557439999999999999999999999999999999999999999999993e-09
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
go() { # TAG extra args
  T=$1; shift
  nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py run s1_c_2.txt $P --in=in/cone --cone=cone_s1_c_2_r3.json --floor=1 --dd=1 --cache=cache --maxn=900000 --end=30 "$@" > $R/$T.log 2>&1
  echo "$T rc $? $(date -u +%H:%M)" >> $R/done.log
}
export -f go; export R P
printf '%s\n' "b_J120 --J=120" "a_J80" "c_chalf --c=0.125" "d_d10 --d=0.1" "e_aim1 --aim=1" "f_aim1_d10 --aim=1 --d=0.1" | xargs -P4 -I{} bash -c 'go {}'
