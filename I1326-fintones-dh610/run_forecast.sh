#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/fintones/solver/newmath
P=/home/nathan/Source/venv-1326n/bin/python
nice -n 10 $P mode_tones_finite.py forecast --procs=3 --solutions=234 --J=60
nice -n 10 $P mode_tones_finite.py forecast --procs=3 --solutions=56 --J=90 --keep=1
