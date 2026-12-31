#!/bin/bash
# r4_ends.sh ROUND FAMILY NAME P [J]: one end of a bisected bracket, run in full (final-outcome side, q auto)
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; F=$2; N=$3; P=$4; J=${5:-80}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py run s2_${F}_2.txt $P --in=in/cone --cone=r5/cone_s2_${F}_2.txt --floor=1 --dd=1 --J=$J --cache=cache --maxn=900000 --end=30 --probe=1 --aim=1 --aimfrom=3 --q=auto --per=2.90256 --ref=.0771 --band=.02 --final=1 > $R/s2_${F}_${N}.log 2>&1
echo "s2_${F} $N rc $? $(date -u +%H:%M)" >> $R/done.log
