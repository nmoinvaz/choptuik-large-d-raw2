#!/bin/bash
# nk_point's center at the e of c90_73r (float(1/98)), to compare with conv.py's M 73, J 90 center (conventions, same system to the harmonics)
cd ~/wboxjoin/solver/inner_conv
while [ ! -s $HOME/outboxjoin/solve/node7_0.json ]; do sleep 5; done; sleep 3
D=$(~/venv/bin/python -c "
import numpy as np
from fractions import Fraction
e=Fraction(float(np.load('$HOME/inboxjoin/c90_73r_90_100.npz')['e'])); print(2+1/e)")
echo "D $D"
OPENBLAS_NUM_THREADS=3 OMP_NUM_THREADS=3 nice -n 10 ~/venv/bin/python nk_point.py $HOME/outboxjoin/solve/node7_0.json $D 76 31 --Jc=130 --Mc=71 --M2=161 --rho=41/1024 --its=100 --centre=1 --save=$HOME/outboxjoin/solve/d100.json
