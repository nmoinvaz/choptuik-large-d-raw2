#!/bin/sh
# each point: walk on 96 harmonics with f64 factors, solve again on 128, hand that state back to the predictor
cd /Users/nathan/Source/out-low4
ulimit -t 14400
N96=0.06,0.17,0.28,0.385,0.49,0.595,0.7,0.8,0.9
for D in "$@"; do
  if [ ! -f s4walk/M96/$D.rts ]; then
  ./drivew.sh walk s4walk 4 $D --M=96 --nodes=$N96 --order=6 --taper=32 --noise=1e-12,1e-16 --tol=1e-8 --iter=12 --min=0.06 --top=1e-3 --constraint=1e-4 --threads=2 || break
  fi
  [ -f s4walk/M96/$D.rts ] || break
  ./drive2.sh fine s4walk 4 $D --nodes=0.048,0.165,0.28,0.385,0.49,0.595,0.7,0.8,0.91 --threads=2 --iter=10 --noise=1e-12,1e-19 --tol=1e-8 --wait=10 || break
  cp s4walk/M96/$D.rts s4walk/M96/rough_$D.rts
  ./rtl10 regrid s4walk/fine128/$D.rts s4walk/M96/$D.rts --M=96 --nodes=$N96 | tail -1
done
echo "chain exit"
