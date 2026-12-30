#!/bin/bash
# checks.sh ROUND: one_strength.py check, plain and with each mutation, exit codes in ROUND/checks.log
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; mkdir -p $R
for m in "" floor drop noise; do
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py check --in=in/cone --cone=cone_s1_c_2_ray.json --cache=cache ${m:+--mutate=$m} > $R/check_${m:-plain}.log 2>&1
  echo "check ${m:-plain} rc $? $(date -u +%H:%M)" >> $R/checks.log
done
