#!/bin/bash
# usage: sample.sh Nq STATE ; one background, one thread, lowest priority
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-vectorw
n=$(basename "$2" .npz)
nice -n 10 C:/Users/nathan/Source/venv-i1274/Scripts/python.exe solver/newmath/light_rays.py sample "$2" --out=D:/choptuik-vectorw-out/in/bg --Nq=$1 --refine=20 > D:/choptuik-vectorw-out/logs/sample_$n.log 2>&1
echo "$n exit $?" >> D:/choptuik-vectorw-out/logs/sample_done.log
