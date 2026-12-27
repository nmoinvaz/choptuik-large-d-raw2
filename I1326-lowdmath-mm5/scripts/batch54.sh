#!/bin/bash
# solution 6 at D 11 from the states at D 12, 13, 14: a start more than 1e-5 off that must come back
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6
{ wait-arriba log --pattern 'solution 10 at D 21' --existing --timeout 20m logs/b52.log > /dev/null; date -u +%H:%M:%S
timeout 2400 nice -n 10 ~/Source/venv-1326k/bin/python tool5/log_chain.py solve $(ls st/r6_D1[234]_*.npz | paste -sd, -) 11 73:3x32+64:1.3:auto --out=st/o6 --it=20 --show --fine; echo "D 11 from 12, 13, 14: exit $?"; date -u +%H:%M:%S; } > logs/b54.log 2>&1
