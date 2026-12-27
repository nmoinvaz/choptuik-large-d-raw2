#!/bin/bash
# the factors and columns in files at real size: same digits and less memory than the same solve in memory (solution 6, D 11, M 73, 2.39 GB)
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; PY=~/Source/venv-1326k/bin/python
{
wait-arriba log --pattern '^walk to D 11' --existing --timeout 110m logs/b40.log
date -u +%H:%M:%S
timeout 1800 nice -n 10 $PY tool4/log_chain.py solve st/s6_D11_M73_J2930_a0.075.txt 11 73:3x32+64:1.3:0.0291:n1:0.4 --out=st/h6 --tol=1e-10 --it=10 --show --fine --dir=st/files6
du -sh st/files6
date -u +%H:%M:%S; echo "files: exit"
} > logs/b42.log 2>&1
