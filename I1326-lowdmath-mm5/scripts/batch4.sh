#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python
wait-arriba log --pattern "END" --existing --interval 5s --timeout 30m logs/batch3.log > /dev/null 2>&1
timeout 600 nice -n 10 $PY prof.py st/b8_D8_M57_N88_1.3_0.0148_1.npz > logs/prof.log 2>&1
timeout 9000 nice -n 10 $PY log_colloc.py walk st/w4 7.5,7,6.5,6,5.5,5 st/b12_D12_M57_N64_1.3_0.08_1.npz,st/b10_D10_M57_N84_1.3_0.0411_1.npz,st/b8_D8_M73_N100_1.3_0.0148_1.npz 65 104 > logs/walk4.log 2>&1
echo "exit $?" >> logs/walk4.log
