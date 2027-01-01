#!/bin/bash
# r66_fix.sh TAG BASE P LO HI CONE PER REF [extra args]: bisection of the end point shift at fixed strength P (r66)
cd /home/nathan/Source/out-cutpick || exit 1
T=$1; B=$2; P=$3; LO=$4; HI=$5; C=$6; PER=$7; REF=$8; shift 8
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength_aim.py fix $B $P $LO $HI --cone=$C --in=in/cone --cache=cache --floor=1 --dd=1 --maxn=150000 --end=30 --probe=1 --per=$PER --ref=$REF --band=.02 --flat=1e-5 --procs=3 --tol=1e-12 "$@" > r66/$T.log 2>&1
echo "$T rc $? $(date -u +%H:%M)" >> r66/done.log
