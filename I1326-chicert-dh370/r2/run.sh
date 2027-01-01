#!/bin/bash
# the runs of l_cert.py with the certified profile of 1/chi (r1): 280 groups, 5 processes
cd ~/Worktrees/choptuik-large-d/chicert/solver/rt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-exb/bin/python
R1=/home/nathan/Source/out-chicert/r1
XB=/home/nathan/Source/out-u2rev/in/exb/I1326-exb-dh370
O=/home/nathan/Source/out-chicert/r2
r() { tag=$1; shift; nice -n 10 $PY l_cert.py run --exist2 $R1 --ichi $R1/ichi_cert.npy --ics 1 --all --procs 5 --out $O/$tag.jsonl "$@" > $O/$tag.log 2>&1; echo "$tag | exit $? | $(tail -1 $O/$tag.log | cut -c1-200)" >> $O/summary.txt; }
r l280_per10 --per 10
r l280_per20 --per 20
r l280_per40 --per 40
r l280_per40_rho3e-6 --per 40 --rho 3.162e-6
r l280_rho1e-6 --per 10 --rho 1e-6
r l280_per80 --per 80
date -u '+%F %H:%M' >> $O/summary.txt
