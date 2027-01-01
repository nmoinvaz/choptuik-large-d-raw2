#!/bin/bash
cd ~/Worktrees/choptuik-large-d/chicert/solver/rt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
R1=/home/nathan/Source/out-chicert/r1
O=/home/nathan/Source/out-chicert/r2
nice -n 10 /home/nathan/Source/venv-exb/bin/python l_cert.py run --exist2 $R1 --ichi $R1/ichi_cert.npy --ics 1 --all --procs 5 --per 80 --rho 3e-7 --out $O/l280_per80_rho3e-7.jsonl > $O/l280_per80_rho3e-7.log 2>&1
echo "l280_per80_rho3e-7 | exit $? | $(tail -1 $O/l280_per80_rho3e-7.log)" >> $O/summary.txt
date -u '+%F %H:%M done' >> $O/summary.txt
