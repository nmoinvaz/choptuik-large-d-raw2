#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6
{ date -u +%H:%M:%S; ~/Source/venv-1326k/bin/python walk4f.py; echo "exit $?"; } > logs/b33.log 2>&1
