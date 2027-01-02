#!/bin/bash
set -e
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/i1326-srev/solver/rt
A="--orbit /home/nathan/Source/out-srev/data/orbit.npz --float /home/nathan/Source/out-lrev/data/I1326-exist2/s2_n80_h3.npz --gdir /home/nathan/Source/out-srev/nc150 --cdir /home/nathan/Source/out-srev/c150 --G 280 --nc 150 --k1 100"
nice -n 10 /home/nathan/Source/venv-1326k/bin/python cone_matrix.py chain --gdir /home/nathan/Source/out-srev/nc150 --cdir /home/nathan/Source/out-srev/c150 --G 280
nice -n 10 /home/nathan/Source/venv-1326k/bin/python cone_matrix.py sweep $A --procs 3 --out /home/nathan/Source/out-srev/sw150
nice -n 10 /home/nathan/Source/venv-1326k/bin/python cone_matrix.py ssum $A --out /home/nathan/Source/out-srev/sw150 --csv /home/nathan/Source/out-srev/sw150/S.csv
