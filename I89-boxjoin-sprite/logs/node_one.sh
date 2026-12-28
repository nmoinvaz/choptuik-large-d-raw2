#!/bin/bash
# one node k of the K = 7 Chebyshev nodes, started from the previous finished one ($2), 3 BLAS threads
k=$1; prev=$2
cd ~/wboxjoin/solver/inner_conv
D=$(~/venv/bin/python -c "
import numpy as np
from fractions import Fraction
K=7; a=Fraction(1,173); b=Fraction(1,98); x=Fraction(round(np.cos(np.pi*(2*$k+1)/(2*K))*2**30), 2**30)
e=(a+b)/2+(b-a)/2*x; print(2+1/e)")
echo "node $k D $D from $prev"
OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 nice -n 10 ~/venv/bin/python nk_point.py $prev $D 76 31 --Jc=130 --Mc=71 --M2=161 --rho=41/1024 --its=100 --centre=1 --save=$HOME/outboxjoin/solve/node7_$k.json
