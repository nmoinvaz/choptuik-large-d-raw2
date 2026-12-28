#!/bin/bash
# the K = 7 Chebyshev nodes of e in [1/173, 1/98], walked upward in e from the D 175 center (float64 goal, a test polynomial for far_box_cone.py)
cd ~/wboxjoin/solver/inner_conv
while [ ! -s $HOME/outboxjoin/solve/c175.json ]; do sleep 10; done; sleep 5
prev=$HOME/outboxjoin/solve/c175.json
for k in 6 5 4 3 2 1 0; do
  D=$(~/venv/bin/python -c "
import numpy as np
from fractions import Fraction
K=7; a=Fraction(1,173); b=Fraction(1,98); x=Fraction(round(np.cos(np.pi*(2*$k+1)/(2*K))*2**30), 2**30)
e=(a+b)/2+(b-a)/2*x; print(2+1/e)")
  echo "node $k D $D"
  nice -n 10 ~/venv/bin/python nk_point.py $prev $D 76 31 --Jc=130 --Mc=71 --M2=161 --rho=41/1024 --its=100 --centre=1 --save=$HOME/outboxjoin/solve/node7_$k.json || exit 1
  prev=$HOME/outboxjoin/solve/node7_$k.json
done
