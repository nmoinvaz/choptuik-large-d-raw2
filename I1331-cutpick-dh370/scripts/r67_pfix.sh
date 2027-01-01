#!/bin/bash
# r67_pfix.sh TAG BASE LO HI CONE PER REF [extra args]: bisection of the strength with the end point not aimed anew (aim 2, no shift) (r67)
cd /home/nathan/Source/out-cutpick || exit 1
T=$1; B=$2; LO=$3; HI=$4; C=$5; PER=$6; REF=$7; shift 7
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py fix $B $LO $HI --in=in/cone --cone=$C --cache=cache --dd=1 --floor=1 --ext=1 --aim=2 --final=1 --flat=1e-5 --procs=3 --maxn=150000 --end=30 --probe=1 --per=$PER --ref=$REF --band=.02 --tol=1e-20 "$@" > r67/$T.log 2>&1
echo "$T rc $? $(date -u +%H:%M)" >> r67/done.log
