#!/bin/bash
# r4_bis_x.sh ROUND FAMILY NAME LO HI PROCS TOL [extra args]: the bisection of r4_bis_to.sh with extra options (--J=120, --floorf=1.05) in log NAME
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; F=$2; N=$3; LO=$4; HI=$5; W=$6; TOL=$7; shift 7
mkdir -p $R
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B \
  /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py fix s2_${F}_2.txt $LO $HI \
  --in=in/cone --cone=${CONE:-r5/cone_s2_${F}_2.txt} --cache=cache --dd=1 --floor=1 --procs=$W --maxn=900000 --end=30 \
  --aim=1 --aimfrom=3 --q=auto --per=${PER:-2.90256} --ref=${REF:-.0771} --band=.02 --final=1 --limit=${LIMIT:-1e-12} --tol=$TOL "$@" > $R/s2_${F}_$N.log 2>&1
echo "s2_${F} $N bisection rc $? $(date -u +%H:%M)" >> $R/done.log
