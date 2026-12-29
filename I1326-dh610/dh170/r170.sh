#!/bin/bash
# r170.sh: solution 4's steady rate at D 30.5369 with 21, 25 and 29 harmonics for the reaction test (dh170); 21 and 25 together, then 29
O=$HOME/Source/out-reaction170; trap 'date -u +%H:%M > $O/end_r170' EXIT; export OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4
cd $HOME/Worktrees/choptuik-large-d/reaction170/solver/newmath || exit 1; PY=$HOME/Source/venv-1326s5/bin/python
run() { nice -n 10 /usr/bin/time -v $PY mode_reaction.py rates $O/s4_D30.5369_M41_J200_a0.07.txt --D=30.5369 --J=110 --M=$1 --lam=1.3895 --scale=1 > $O/rate_M$1.log 2>&1; echo "M $1 rc $? $(date -u +%H:%M)" >> $O/done.log; }
run 21 & run 25 & wait
run 29
