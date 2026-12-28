#!/bin/bash
cd ~/wlowrot/solver/inner_conv; export OPENBLAS_NUM_THREADS=1
S=~/outlowrot/I1335-low/statesA; S1=~/outlowrot/I1335-low/states; PY=~/venv/bin/python
run() { echo "\$ $*"; ( set -o pipefail; ulimit -v 2500000; nice -n 10 "$@" 2>&1 | tail -n ${TAILN:-3} | cut -c1-300 ); echo "exit $?"; }
for D in 150 100 70 67.74 60.01 55 50 45.05; do run $PY mode_tensor.py zero $S/first_$D.npz --tol=1e-5; done
run $PY mode_tensor.py zero $S/first_70.npz --tol=1e-5 --mutate=parity
for D in 150 100 70 60.01; do run $PY mode_tensor.py resid 2 $D --states=$S --lam=-2; done
run $PY mode_tensor.py resid 2 70 --states=$S --lam=-2 --mutate=angular
for D in 150 100 70 60.01; do run $PY mode_vector.py resid 2 $D --states=$S --lam=-1.05 --parity=odd; done
run $PY mode_vector.py resid 2 70 --states=$S --lam=-1.05 --parity=odd --mutate=angular
run $PY mode_wave_grid.py controls --which=a1 --states=$S --D=70 --lam=-2
run $PY mode_wave_grid.py controls --which=nfriction
run $PY mode_vector.py flat
run $PY mode_tensor.py flat
