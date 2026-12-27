#!/bin/bash
# the second program's eigenvalues for solutions 8, 9, 10 at two sizes each, in the states' own variable
cd /c/Users/nathan/Source/out-modes8 || exit 9; P=/c/Users/nathan/Source/venv-choptuik-314/Scripts/python.exe; export OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4 PYTHONIOENCODING=utf-8; : > rc.txt
one() { mkdir -p o$1; "$P" -u mode_shift_review2.py rates n$1.txt --J=$2 --M=$3 --b=1 --out=o$1 --csv=mode_field.csv --solution=$1 > r$1_$2_$3.log 2>&1; echo "$1 $2 $3 rc $? $(date -u +%T)" >> rc.txt; }
one 8 100 35; one 8 110 39; one 9 110 37; one 9 120 41; one 10 120 43; one 10 130 45; echo "modes8 end" >> rc.txt
