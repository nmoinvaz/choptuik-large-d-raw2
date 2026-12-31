#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/sph2/solver/newmath
for T in vector test; do for L in 2 3 4; do
  [ $T = vector ] && [ $L = 2 ] && continue
  nice -n 10 /home/nathan/Source/venv-1326s5/bin/python vector_waves.py rates /home/nathan/Source/out-sph2/r2/bgC/D4.1312500000000085_nq400.npz $L --type=$T --csv=/home/nathan/Source/out-sph2/r2/s2/${T:0:3}_D4.13_l$L.csv > /home/nathan/Source/out-sph2/r2/s2/${T:0:3}_D4.13_l$L.log 2>&1
done; done
