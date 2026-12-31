#!/bin/bash
# test535.sh: D 5.35 from a start cut to the line of k 4..12, solved at noise 1e-12 and then 1e-19 with exact factors: do the
# equations hold the harmonics above 16 on the line?
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=12
O=/Users/nathan/Source/out-s5walk
py=/Users/nathan/Source/venv-1336dd/bin/python
mkdir -p $O/t535
$py $O/clean.py $O/down6/5.35.pred.rts $O/t535/start.rts --fit=4:12 --leave=1.5
{
  date -u '+begin %Y-%m-%d %H:%M:%S'
  nice -n 10 gtimeout 3600 /usr/bin/time -l $O/bin/rtl10 newton $O/t535/start.rts $O/t535/5.35.rts --kc=256 --ks=320 --weak=288 \
    --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=1 --accept=1e-6 --iter=8 --noise=1e-12,1e-19 --pass=3e-5 --tol=1e-6 --prior=1e-6 2>&1
  date -u '+end %Y-%m-%d %H:%M:%S'
} > $O/t535/5.35.log
