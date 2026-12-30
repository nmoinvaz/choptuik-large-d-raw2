#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326s5/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_D4.0000_M96.npz
L=-0.017066+0.5375j
cd /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/4c86f39c-6852-471e-92e6-9410db7353d8/scratchpad
nice -n 10 $PY t12.py 12 $L o12.pkl > t12_12.log 2>&1
nice -n 10 $PY t13.py $S 12 $L o12.pkl g12.pkl > t13_12.log 2>&1
nice -n 10 $PY t14.py $S 12 $L o12.pkl g12_all.pkl > t14_12.log 2>&1
echo chain-done >> t14_12.log
