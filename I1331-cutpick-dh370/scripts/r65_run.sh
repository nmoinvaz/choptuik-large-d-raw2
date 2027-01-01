#!/bin/bash
# r65_run.sh TAG BASE P USHIFT MAXN [extra args]: one run at fixed p on a cone that is not aimed anew (aim 2), end time shifted by USHIFT (r65)
cd /home/nathan/Source/out-cutpick || exit 1
T=$1; B=$2; P=$3; U=$4; M=$5; shift 5
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py run $B $P --in=in/cone --cone=${CONE:-r5/cone_s2_c_2.txt} --floor=1 --dd=1 --cache=cache --maxn=$M --end=30 --probe=1 --aim=2 --ushift=$U --per=2.90256 --ref=.0771 --band=.02 --final=1 "$@" > r65/$T.log 2>&1
echo "$T rc $? $(date -u +%H:%M)" >> r65/done.log
