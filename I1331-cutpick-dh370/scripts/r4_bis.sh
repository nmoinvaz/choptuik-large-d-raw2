#!/bin/bash
# r4_bis.sh ROUND FAMILY LO HI PROCS [MUTATE]: bisection of the aimed edge of solution 2's family to width 1e-20, final-outcome side
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; F=$2; LO=$3; HI=$4; W=$5; MUT=${6:+--mutate=$6}
mkdir -p $R
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B \
  /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py fix s2_${F}_2.txt $LO $HI \
  --in=in/cone --cone=r5/cone_s2_${F}_2.txt --cache=cache --dd=1 --floor=1 --procs=$W --maxn=900000 --end=30 \
  --aim=1 --aimfrom=3 --q=auto --per=2.90256 --ref=.0771 --band=.02 --final=1 --limit=1e-12 --tol=1e-20 $MUT > $R/s2_${F}_bis.log 2>&1
echo "s2_${F} bisection rc $? $(date -u +%H:%M)" >> $R/done.log
