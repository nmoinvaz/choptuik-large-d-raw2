#!/bin/bash
# nk_point's center at the e of node 0 of D150nodes (conv.py M 21, J 75), to compare conventions (phase, harmonic sign, scale); float64 goal
cd ~/wboxjoin/solver/inner_conv
while [ ! -s $HOME/outboxjoin/solve/c175.json ]; do sleep 10; done; sleep 5
D=$(~/venv/bin/python -c "
import numpy as np
from fractions import Fraction
e=Fraction(float(np.load('$HOME/inboxjoin/D150nodes/node0_0.006645350678.npz')['e'])); print(2+1/e)")
echo "D $D"
OPENBLAS_NUM_THREADS=3 OMP_NUM_THREADS=3 nice -n 10 ~/venv/bin/python nk_point.py $HOME/outboxjoin/solve/c175.json $D 76 31 --Jc=130 --Mc=71 --M2=161 --rho=41/1024 --its=100 --centre=1 --save=$HOME/outboxjoin/solve/d150_node0.json
