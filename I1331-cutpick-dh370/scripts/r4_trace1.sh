#!/bin/bash
# r4_trace1.sh ROUND NAME P: one end of r42's bracket on solution 1's data with the step by step trace (npz)
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; N=$2; P=$3
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength_jump.py run s1_c_2.txt $P --out=$R/s1_c_${N}.npz --in=in/cone --cone=cone_s1_c_2_r3.json --floor=1 --dd=1 --cache=cache --maxn=900000 --end=30 --probe=1 --aim=1 --aimfrom=3 --q=auto --ref=.0545 --band=.02 --trace=500 > $R/s1_c_${N}.log 2>&1
echo "s1_c $N rc $? $(date -u +%H:%M)" >> $R/done.log
