#!/bin/sh
for a in $*; do f=/Users/nathan/Source/out-repro/run/s3_N$a; OPENBLAS_NUM_THREADS=6 nice -n 10 /Users/nathan/Source/venv-repro/bin/python -u solver/newmath/restart_harmonics.py solve 3 --N=$a --M=192 --state=$f.npz --solver=/Users/nathan/Source/out-repro/in/expert --data=/Users/nathan/Source/out-repro/in/solution_harmonics.csv > $f.log 2>&1; echo "N $a exit $?"; done
