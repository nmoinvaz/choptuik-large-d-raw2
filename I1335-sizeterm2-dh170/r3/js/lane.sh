#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath
for J in "$@"; do
  mkdir -p /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/4c86f39c-6852-471e-92e6-9410db7353d8/scratchpad/js$J
  nice -n 10 /home/nathan/Source/venv-1326s5/bin/python -u size_match.py chain /home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_D4.0000_M96.npz --J=$J --ku=36 --procs=3 --guess=-0.0174+0.5374j --work=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/4c86f39c-6852-471e-92e6-9410db7353d8/scratchpad/js$J --out=/home/nathan/Source/out-sizeterm2/js/chain_D4_J$J.json > /home/nathan/Source/out-sizeterm2/js/J$J.log 2>&1
  echo "J$J exit $?" >> /home/nathan/Source/out-sizeterm2/js/lanes.log
done
