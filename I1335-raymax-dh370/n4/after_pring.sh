#!/bin/bash
M=/home/nathan/Source/out-raymax
wait-arriba proc --full "n4/pring3.sh" --timeout 120m
$M/c1/pcheck.sh
cd /home/nathan/Worktrees/choptuik-large-d/raymax
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /home/nathan/Source/venv-1336dd/bin/python solver/newmath/turns_collapse.py matched $M/bg/lowDmac15_D3.5000_M160_nq400.npz --halves=4 --nph=12 --echo=solver/newmath/turns_collapse_echo.csv --mutate=twice > $M/m1/mutate_twice.log 2>&1
echo "matched twice exit $?" >> $M/m1/mutate_twice.txt
