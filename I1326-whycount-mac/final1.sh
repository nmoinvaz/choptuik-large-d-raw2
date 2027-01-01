#!/bin/bash
cd ~/Worktrees/choptuik-large-d/count
export OPENBLAS_NUM_THREADS=1
P="nice -n 10 $HOME/Source/venv-i1239o/bin/python -B solver/newmath/why_count.py"
for c in toy full curves finite "css --top=20"; do echo "== $c"; $P $c; echo "exit $?"; date -u +%H:%M; done
