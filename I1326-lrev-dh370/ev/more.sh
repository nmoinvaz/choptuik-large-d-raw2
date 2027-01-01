#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PATH=$HOME/.local/bin:$PATH
cd /home/nathan/Worktrees/choptuik-large-d/i1326-lrev
R="nice -n 10 /home/nathan/Source/venv-1326k/bin/python solver/rt/l_review.py"; X="--exist2 /home/nathan/Source/out-lrev/data/I1326-exist2"; IC="--ichi /home/nathan/Source/out-lrev/data/I1326-lcert-dh370/r4/ichi_float.npy"; OB="--orbit /home/nathan/Source/out-lrev/data/I1326-exist2/s2_n80_h3.npz"
for g in 260 146; do $R lower $OB --group $g --starts 10 --out /home/nathan/Source/out-lrev/log/lower_$g.json > /home/nathan/Source/out-lrev/log/lower_$g.log 2>&1; echo "lower $g rc $?"; done
for g in 260 146; do for s in 1 2; do echo "group $g seed $s"; $R chain $X $OB $IC --group $g --seed $s 2>&1 | tail -n 3; echo "exit ${PIPESTATUS[0]}"; done; done > /home/nathan/Source/out-lrev/ev/chain_groups2.txt 2>&1
