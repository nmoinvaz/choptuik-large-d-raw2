#!/bin/bash
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/fintones/solver/newmath
nice -n 10 ~/Source/venv-1326n/bin/python mode_tones_finite.py forecast --solutions=456 --J=120 --K=6 --procs=3 --keep=1
