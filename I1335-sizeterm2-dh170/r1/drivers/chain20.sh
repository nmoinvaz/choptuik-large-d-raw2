#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326s5/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_D4.0000_M96.npz
L=-0.017386+0.537403j
cd /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/4c86f39c-6852-471e-92e6-9410db7353d8/scratchpad
nice -n 10 $PY t6.py $S 20 g20.pkl o20.pkl $L > t6_20.log 2>&1
nice -n 10 $PY t12.py 20 $L o20.pkl > t12_20.log 2>&1
nice -n 10 $PY t13.py $S 20 $L o20.pkl g20.pkl > t13_20.log 2>&1
nice -n 10 $PY t14.py $S 20 $L o20.pkl g20_all.pkl > t14_20.log 2>&1
echo chain-done >> t14_20.log
