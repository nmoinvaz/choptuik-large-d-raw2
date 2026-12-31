#!/bin/bash
# r4_trace.sh ROUND FAMILY NAME P [extra args]: one end of a bracket with a step by step trace (npz), same options as r4_ends.sh
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; F=$2; N=$3; P=$4; shift 4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength_jump.py run s2_${F}_2.txt $P --out=$R/s2_${F}_${N}.npz --in=in/cone --cone=r5/cone_s2_${F}_2.txt --floor=1 --dd=1 --cache=cache --maxn=900000 --end=30 --probe=1 --aim=1 --aimfrom=3 --q=auto --per=2.90256 --ref=.0771 --band=.02 --final=1 --trace=500 "$@" > $R/s2_${F}_${N}.log 2>&1
echo "s2_${F} $N rc $? $(date -u +%H:%M)" >> $R/done.log
