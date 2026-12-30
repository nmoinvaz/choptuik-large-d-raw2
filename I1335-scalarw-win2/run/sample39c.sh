#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-scalarw
O=D:/choptuik-scalarw-out/in
for n in 3.9500_M96 3.9000_M96 3.8500_M96; do
    nice -n 10 C:/Users/nathan/Source/venv-i1274/Scripts/python.exe solver/newmath/light_rays.py sample $O/states/d39c_D$n.npz --out=$O/bg400 --Nq=400 --refine=20
    echo "$(date -u +%H:%M) $n exit $?"
done
echo "sampling done"
nice -n 10 C:/Users/nathan/Source/venv-i1274/Scripts/python.exe solver/newmath/scalar_waves.py bg $O/bg400/d39c*.npz
echo "bg exit $?"
