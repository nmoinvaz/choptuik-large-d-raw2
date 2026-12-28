#!/bin/bash
# walk the D = inf centre (rho 41/1024) down to D 175 at box 5's options; float64 goal, test only
cd ~/wboxjoin/solver/inner_conv
prev=$HOME/in361b/centre_sol1_inf130.json
for D in 300 250 200 175; do
  nice -n 10 ~/venv/bin/python nk_point.py $prev $D 76 31 --Jc=130 --Mc=71 --M2=161 --rho=41/1024 --its=100 --centre=1 --save=$HOME/outboxjoin/solve/c$D.json || exit 1
  prev=$HOME/outboxjoin/solve/c$D.json
done
