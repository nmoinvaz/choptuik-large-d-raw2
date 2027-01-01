#!/bin/bash
# one lane of solution 6 runs: args are "file:grid" pairs; output in r2
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/growth6
O=/home/nathan/Source/out-growth6
for j in "$@"; do
  f=${j%:*}; g=${j#*:}
  nice -n 10 /usr/bin/time -v /home/nathan/Source/venv-1326s5/bin/python solver/newmath/growth_low_d.py rates $O/in/$f.txt 6 --grid=$g --out=$O/r2/${f}_$g.csv > $O/r2/${f}_$g.log 2>&1
done
