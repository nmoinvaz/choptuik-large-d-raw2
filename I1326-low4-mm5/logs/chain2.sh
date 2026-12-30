#!/bin/sh
# each point: walk on 96 harmonics with exact factors, solve again on 128, hand that state back to the predictor
cd /Users/nathan/Source/out-low4
ulimit -t 30000
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
N96=0.06,0.17,0.28,0.385,0.49,0.595,0.7,0.8,0.9
P=/Users/nathan/Source/venv-1326k/bin/python
for D in "$@"; do
  ./drive2.sh walk s4walk 4 $D --M=96 --nodes=$N96 --order=6 --taper=32 --noise=1e-12,1e-19 --tol=1e-8 --iter=10 --min=0.04 --top=1e-3 --constraint=1e-4 --threads=3 || break
  [ -f s4walk/M96/$D.rts ] || break
  nice -n 10 $P polish.py $D s4walk/M96/$D.rts fine128b 128 0.048,0.165,0.28,0.385,0.49,0.595,0.7,0.8,0.91 3 walk || break
  cp s4walk/M96/$D.rts s4walk/M96/rough_$D.rts
  ./rtl10 regrid s4walk/fine128b/$D.rts s4walk/M96/$D.rts --M=96 --nodes=$N96 | tail -1
done
echo "chain exit"
