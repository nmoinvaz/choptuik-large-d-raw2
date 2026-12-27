#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6
{ wait-arriba log --pattern '^exit' --existing --timeout 40m logs/b25.log; ~/Source/venv-1326k/bin/python walk4.py; } > logs/b28.log 2>&1
