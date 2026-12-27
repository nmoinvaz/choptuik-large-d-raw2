#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python
{
wait-arriba pid --timeout 40m $1
date -u +%H:%M:%S
timeout 1800 nice -n 10 $PY tool4/log_chain.py solve $(ls st/p4_D6_M101_N26+26+26+26+26+25+25+39_*.npz) 6 101:26+26@0.843+26@0.745+26@0.684+26@0.645+25@0.621+25@0.606+39@0.596:1.2:0.00224:n1:0.7 --out=st/h4 --fine --show
date -u +%H:%M:%S
$PY walk6.py; echo "exit $?"
} > logs/b36.log 2>&1
