#!/bin/zsh
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2
cd ~/wwavelow/solver/inner_conv
cat $1 | xargs -P 3 -I{} zsh -c "nice -n 10 ~/venv/bin/python mode_wave_grid2.py {}"
