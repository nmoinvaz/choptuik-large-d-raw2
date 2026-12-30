#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326s5/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_D4.0000_M96.npz
L=-0.017367+0.537409j
cd /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/4c86f39c-6852-471e-92e6-9410db7353d8/scratchpad
nice -n 10 $PY t6.py $S 16 g16.pkl o16.pkl $L > t6_16.log 2>&1
nice -n 10 $PY t12.py 16 $L o16.pkl > t12_16.log 2>&1
nice -n 10 $PY t13.py $S 16 $L o16.pkl g16.pkl > t13_16.log 2>&1
nice -n 10 $PY t14.py $S 16 $L o16.pkl g16_all.pkl > t14_16.log 2>&1
echo chain-done >> t14_16.log
