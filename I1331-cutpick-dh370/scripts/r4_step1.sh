#!/bin/bash
# step1.sh ROUND: the aimed edge at p = 2.5e-11, 3.5e-11, 4.5e-11, double-double, with probes
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; mkdir -p $R
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
go() {
  T=$1; P=$2
  nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py run s1_c_2.txt $P --in=in/cone --cone=cone_s1_c_2_r3.json --floor=1 --dd=1 --cache=cache --maxn=900000 --end=30 --probe=1 --aim=1 --aimfrom=3 > $R/$T.log 2>&1
  echo "$T rc $? $(date -u +%H:%M)" >> $R/done.log
}
export -f go; export R
printf '%s\n' "p2.5e-11 2.5e-11" "p3.5e-11 3.5e-11" "p4.5e-11 4.5e-11" | xargs -P3 -I{} bash -c 'go {}'
