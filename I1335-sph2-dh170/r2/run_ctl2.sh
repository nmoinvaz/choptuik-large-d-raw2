#!/bin/bash
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
wait-arriba pid 2339463 || true
nice -n 10 /home/nathan/Source/venv-1326s5/bin/python nonspherical_second.py sw rates /home/nathan/Source/out-sph2/r2/bg/lowDmac15_D3.5000_M160_o96_nq400_shift.npz 2 --refine=0 --checks=0 --csv=/home/nathan/Source/out-sph2/r2/ctl_shift.csv > /home/nathan/Source/out-sph2/r2/ctl_shift.log 2>&1 &
wait-arriba pid 2360788
nice -n 10 /home/nathan/Source/venv-1326s5/bin/python nonspherical_second.py sw rates /home/nathan/Source/out-sph2/r2/bg/lowDmac15_D3.5000_M160_o96_nq400.npz 2 --refine=0 --checks=0 --mutate=coupling --csv=/home/nathan/Source/out-sph2/r2/ctl_coupling.csv > /home/nathan/Source/out-sph2/r2/ctl_coupling.log 2>&1
wait
