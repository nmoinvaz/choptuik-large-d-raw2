#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PATH=$HOME/.local/bin:$PATH
cd /home/nathan/Worktrees/choptuik-large-d/i1326-lrev
R="nice -n 10 /home/nathan/Source/venv-1326k/bin/python solver/rt/l_review.py"; X="--exist2 /home/nathan/Source/out-lrev/data/I1326-exist2"; IC="--ichi /home/nathan/Source/out-lrev/data/I1326-lcert-dh370/r4/ichi_float.npy"
$R run $X $IC --group 146 --n 1000 --per 80 --out /home/nathan/Source/out-lrev/log/g146_n1000_p80.json > /home/nathan/Source/out-lrev/log/g146_n1000_p80.log 2>&1
$R run $X $IC --group 260 --n 2000 --per 80 --out /home/nathan/Source/out-lrev/log/g260_n2000_p80.json > /home/nathan/Source/out-lrev/log/g260_n2000_p80.log 2>&1
