#!/bin/bash
# quick commands of review_block_join.py with exit codes and the decisive line, appended to cmds.log
cd ~/wjoinrev/solver/inner_conv; export PYTHONPATH=$HOME/wjoinrev/hp:$HOME/wjoinrev/solver OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
C=$HOME/injoin/c90_73r_90_100.npz; P=~/venv/bin/python; out=~/outjoinrev/cmds.log; : > $out
run() { label="$1"; shift; "$@" > /tmp/fr.out 2>&1; e=$?; echo "[$e] $label :: $(grep -E "${KEY:-.}" /tmp/fr.out | tail -n 1 | cut -c1-200)" >> $out; }
KEY="largest margin" run "closing" nice -n 10 $P review_block_join.py closing
KEY="^exit" run "check --center" nice -n 10 $P review_block_join.py check --center=$C
for m in nogdag norest lamafter g1 goneside cwrong noinner; do KEY="^FAIL" run "check --mutate=$m" nice -n 10 $P review_block_join.py check --mutate=$m --center=$C; done
KEY="largest ratio" run "search" nice -n 10 $P review_block_join.py search --iters=4000 --starts=8
KEY="kappa as computed" run "kap" nice -n 10 $P review_block_join.py kap --fields=$HOME/injoin/f90r.pkl
