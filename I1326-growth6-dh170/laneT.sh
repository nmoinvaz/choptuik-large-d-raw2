#!/bin/bash
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/growth6
O=/home/nathan/Source/out-growth6
for g in "$@"; do
  nice -n 10 /home/nathan/Source/venv-1326s5/bin/python solver/newmath/growth_low_d.py rates $O/in/s5_6.25.rts 5 --grid=$g --out=$O/r3/s5_6.25_$g.csv --norm=1 > $O/r3/s5_6.25_$g.log 2>&1
done
