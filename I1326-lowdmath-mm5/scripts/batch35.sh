#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6
{ date -u +%H:%M:%S; ~/Source/venv-1326k/bin/python walk5.py; echo "exit $?"; } > logs/b35.log 2>&1
