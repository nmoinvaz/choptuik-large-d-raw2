#!/bin/bash
# extras.sh ROUND: single dd runs at the tuned strength of r4 with smaller d and aiming from the third crossing
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; mkdir -p $R
P=5.1298730557439999999999999999999999999999999999999999999993e-09
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
go() {
  T=$1; shift
  nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py run s1_c_2.txt $P --in=in/cone --cone=cone_s1_c_2_r3.json --floor=1 --dd=1 --cache=cache --maxn=900000 --end=30 --probe=1 "$@" > $R/$T.log 2>&1
  echo "$T rc $? $(date -u +%H:%M)" >> $R/done.log
}
export -f go; export R P
printf '%s\n' "g_d025 --d=0.025" "h_d0125 --d=0.0125" "i_aim1_from3 --aim=1 --aimfrom=3" | xargs -P2 -I{} bash -c 'go {}'
