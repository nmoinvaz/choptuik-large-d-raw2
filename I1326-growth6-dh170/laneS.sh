#!/bin/bash
# runs of solution 6 that keep the factors of the half period: args "file:grid"
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/growth6
O=/home/nathan/Source/out-growth6
for j in "$@"; do
  f=${j%:*}; g=${j#*:}
  nice -n 10 /home/nathan/Source/venv-1326s5/bin/python solver/newmath/growth_low_d.py rates $O/in/$f.txt 6 --grid=$g --out=$O/r3/${f}_$g.csv --norm=1 > $O/r3/${f}_$g.log 2>&1
done
