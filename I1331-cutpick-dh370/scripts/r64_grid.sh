#!/bin/bash
# r64_grid.sh FAMILY NAME P J MAXN: one end of a narrowed bracket at another grid size J, cut after MAXN steps (r64)
cd /home/nathan/Source/out-cutpick || exit 1
F=$1; N=$2; P=$3; J=$4; M=$5
mkdir -p r64
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength_jump.py run s2_${F}_2.txt $P --out=r64/s2_${F}_${N}_J$J.npz --in=in/cone --cone=r5/cone_s2_${F}_2.txt --floor=1 --dd=1 --cache=cache --maxn=$M --end=30 --probe=1 --aim=1 --aimfrom=3 --q=auto --per=2.90256 --ref=.0771 --band=.02 --final=1 --trace=500 --J=$J > r64/s2_${F}_${N}_J$J.log 2>&1
echo "s2_${F} $N J$J maxn $M rc $? $(date -u +%H:%M)" >> r64/done.log
