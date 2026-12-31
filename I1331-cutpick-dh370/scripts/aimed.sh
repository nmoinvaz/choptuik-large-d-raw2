#!/bin/bash
# aimed.sh ROUND: single dd runs with the edge aimed anew from the third crossing, at four strengths
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; mkdir -p $R
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
go() { # TAG P extra args
  T=$1; P=$2; shift 2
  nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py run s1_c_2.txt $P --in=in/cone --cone=cone_s1_c_2_r3.json --floor=1 --dd=1 --cache=cache --maxn=900000 --end=30 --probe=1 --aim=1 --aimfrom=3 "$@" > $R/$T.log 2>&1
  echo "$T rc $? $(date -u +%H:%M)" >> $R/done.log
}
export -f go; export R
printf '%s\n' "f_aim3_d10 5.1298730557439999999999999999999999999999999999999999999993e-09 --d=0.1" "j_p0 0" "k_p2.5e-9 2.5e-9" "l_pm2.5e-9 -2.5e-9" | xargs -P4 -I{} bash -c 'go {}'
