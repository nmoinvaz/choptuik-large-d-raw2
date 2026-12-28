#!/bin/bash
cd ~/wlowrot/solver/inner_conv; export OPENBLAS_NUM_THREADS=1
S=~/outlowrot/I1335-low/statesA; PY=~/venv/bin/python
run() { echo "\$ $*"; ( set -o pipefail; ulimit -v 2500000; nice -n 10 "$@" 2>&1 | tail -n 3 | cut -c1-300 ); echo "exit $?"; }
for D in 100 60.01 45.05; do
run $PY mode_tensor.py count 2 $D --states=$S --parity=even
run $PY mode_vector.py count 2 $D --states=$S --parity=even --a=-1.5
run $PY mode_vector.py count 2 $D --states=$S --parity=even --a=-0.5
done
