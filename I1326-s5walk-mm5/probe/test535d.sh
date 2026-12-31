#!/bin/bash
# test535d.sh: D 5.35 from the predicted start cut at 2 times the line of k 4..14, noise 1e-12, against the walk's cut at 3 times
# the line of k 8..18 (down6/5.35.log)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=12
O=/Users/nathan/Source/out-s5walk
py=/Users/nathan/Source/venv-1336dd/bin/python
mkdir -p $O/t535d
$py $O/clean.py $O/down6/5.35.pred.rts $O/t535d/start.rts --fit=4:14 --leave=2
{
  date -u '+begin %Y-%m-%d %H:%M:%S'
  nice -n 10 gtimeout 1800 /usr/bin/time -l $O/bin/rtl10 newton $O/t535d/start.rts $O/t535d/5.35.rts --kc=256 --ks=320 --weak=288 \
    --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=0 --accept=1e-6 --iter=8 --noise=1e-12 --pass=3e-5 --tol=3e-6 --prior=1e-6 2>&1
  date -u '+end %Y-%m-%d %H:%M:%S'
} > $O/t535d/5.35.log
