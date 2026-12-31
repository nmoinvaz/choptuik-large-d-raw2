export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
wait-arriba pid 2371081
nice -n 10 /home/nathan/Source/venv-1326s5/bin/python nonspherical_second.py sw rates /home/nathan/Source/out-sph2/r2/bg/lowDmac15_D3.5000_M160_o96_nq400.npz 2 --refine=0 --checks=0 --wrongl=1 --csv=/home/nathan/Source/out-sph2/r2/ctl_wrongl.csv > /home/nathan/Source/out-sph2/r2/ctl_wrongl.log 2>&1
