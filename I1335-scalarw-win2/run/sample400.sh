#!/bin/bash
# resample on 400 nodes the backgrounds at D <= 3.65, one after the other
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-scalarw
V=D:/choptuik-vectorw-out/in/states; H=D:/choptuik-scalarw/hp/data/lowD_states; O=D:/choptuik-scalarw-out/in
for s in $V/lift1231_D3.5500_M256.npz $V/lift1231_D3.6000_M160.npz $H/lowDvh_D3.6000_M128.npz $H/lowDmac15_D3.6500_M128.npz $H/lowDhm_D3.6500_M96.npz $O/states/lift1231_D3.5000_M192.npz $V/lift1231_D3.5000_M256.npz; do
    nice -n 10 C:/Users/nathan/Source/venv-i1274/Scripts/python.exe solver/newmath/light_rays.py sample $s --out=$O/bg400 --Nq=400 --refine=20
    echo "$(date -u +%H:%M) $(basename $s) exit $?"
done
echo "sampling done"
