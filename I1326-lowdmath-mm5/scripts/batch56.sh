#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4
{ wait-arriba log --pattern '^D 11 from 12' --existing --timeout 20m logs/b54.log > /dev/null; date -u +%H:%M:%S; ~/Source/venv-1326k/bin/python walk10.py; echo "exit $?"; } > logs/b56.log 2>&1
