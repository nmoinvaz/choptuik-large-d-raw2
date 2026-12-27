export PYTHONPATH=/home/nathan/Source/out-1326walk2/md-107a-site
W=/home/nathan/Worktrees/choptuik-large-d/wip-i1326-walk2
PY=/home/nathan/Source/venv-1326s5/bin/python
CHAIN="$PY $W/solver/inner_conv/log_chain.py"; TEST="$PY $W/solver/inner_conv/log_inputs.py"
export RAYON_NUM_THREADS=${TH:-6} OMP_NUM_THREADS=${TH:-6} OPENBLAS_NUM_THREADS=${TH:-6}
