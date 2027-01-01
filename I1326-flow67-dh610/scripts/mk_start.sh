#!/bin/bash
# mk_start.sh SRC OUT [pieces] [deg]: a flow_period start from a Python-flow .npz (or a .rts)
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:$PATH FLOW_REPO=/home/nathan/Worktrees/choptuik-large-d/flow67 FLOW_STATES=/home/nathan/Source/out-flow67/in/states OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
W=$FLOW_REPO
export PYTHONPATH=$W/solver/newmath:$W/solver:$W/solver/rt
cd $W && exec nice -n 10 /home/nathan/Source/venv-1236/bin/python /home/nathan/Source/out-flow67/fp/solver/newmath/flow_period.py start "$1" "$2" --pieces=${3:-20} --deg=${4:-16}
