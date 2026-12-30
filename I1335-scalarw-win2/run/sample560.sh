#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-scalarw
V=D:/choptuik-vectorw-out/in/states; H=D:/choptuik-scalarw/hp/data/lowD_states; O=D:/choptuik-scalarw-out/in
one() { nice -n 10 C:/Users/nathan/Source/venv-i1274/Scripts/python.exe solver/newmath/light_rays.py sample $2 --out=$O/bg400 --Nq=$1 --refine=20; echo "$(date -u +%H:%M) nq$1 $(basename $2) exit $?"; }
one 400 $H/d4hm_D4.0000_M96.npz
one 400 $V/lift1231_D3.8000_M128.npz
echo "first two done"
one 560 $O/states/lift1231_D3.4000_M192.npz
one 560 $V/lift1231_D3.4000_M256.npz
echo "sampling done"
