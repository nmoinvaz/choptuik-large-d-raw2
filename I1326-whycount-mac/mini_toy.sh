#!/bin/bash
cd ~/Source/choptuik-1326count
export OPENBLAS_NUM_THREADS=1
P="nice -n 10 $HOME/Source/venv-1326t/bin/python -B solver/newmath/why_count.py"
for c in "$@"; do $P $c; echo "exit $?"; done
echo done
