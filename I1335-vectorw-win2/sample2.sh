#!/bin/bash
# usage: sample2.sh Nq STATE refine
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-vectorw
n=$(basename "$2" .npz)
nice -n 10 C:/Users/nathan/Source/venv-i1274/Scripts/python.exe solver/newmath/light_rays.py sample "$2" --out=D:/choptuik-vectorw-out/in/bg --Nq=$1 --refine=$3 > D:/choptuik-vectorw-out/logs/sample_${n}_r$3.log 2>&1
echo "$n refine $3 exit $?" >> D:/choptuik-vectorw-out/logs/sample_done.log
