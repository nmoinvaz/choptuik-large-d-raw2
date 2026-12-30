#!/bin/sh
# each point: walk on 96 harmonics through noise 1e-12, 1e-16, 1e-19, solve again on 128, hand that state to the predictor
cd /Users/nathan/Source/out-low4
ulimit -t 30000
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
N96=0.06,0.17,0.28,0.385,0.49,0.595,0.7,0.8,0.9
N128=0.048,0.165,0.28,0.385,0.49,0.595,0.7,0.8,0.91
P=/Users/nathan/Source/venv-1326k/bin/python
for D in "$@"; do
  if [ -f s4walk/coarse96/$D.rts ]; then
    FROM=s4walk/coarse96/$D.rts
  elif [ -f s4walk/M96/$D.rts.new ]; then
    NOISE=1e-12,1e-16,1e-19 ITER=16 nice -n 10 $P polish.py $D s4walk/M96/$D.rts.new coarse96 96 $N96 4 walk || break
    FROM=s4walk/coarse96/$D.rts
  else
    ./drive2.sh walk s4walk 4 $D --M=96 --nodes=$N96 --order=6 --taper=32 --noise=1e-12,1e-16,1e-19 --tol=1e-8 --iter=16 --min=0.04 --top=1e-3 --constraint=1e-4 --threads=4 || break
    [ -f s4walk/M96/$D.rts ] || break
    FROM=s4walk/M96/$D.rts
  fi
  NOISE=1e-12,1e-16,1e-19 ITER=16 nice -n 10 $P polish.py $D $FROM fine128b 128 $N128 4 walk || break
  [ -f s4walk/M96/$D.rts ] && cp s4walk/M96/$D.rts s4walk/M96/rough_$D.rts
  ./rtl10 regrid s4walk/fine128b/$D.rts s4walk/M96/$D.rts --M=96 --nodes=$N96 | tail -1
done
echo "chain exit"
