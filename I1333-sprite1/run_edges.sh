#!/bin/zsh
cd ~/wwinding/solver/newmath
P=~/venv/bin/python
nice -n 10 $P no_echo_pairs.py --D=6 --j=2 --K=100 --edge=-6 > ~/outwinding/edge_6_2_100.log 2>&1
nice -n 10 $P no_echo_pairs.py --D=6 --j=2 --K=125 --edge=-6 > ~/outwinding/edge_6_2_125.log 2>&1
nice -n 10 $P no_echo_pairs.py --D=12 --j=1 --K=100 --edge=-40 > ~/outwinding/edge_12_1_100.log 2>&1
nice -n 10 $P no_echo_pairs.py --D=12 --j=1 --K=60 --edge=-30 > ~/outwinding/edge_12_1_60.log 2>&1
nice -n 10 $P no_echo_pairs.py --D=12 --j=1 --K=100 --exponent > ~/outwinding/exponent_12_1.log 2>&1
nice -n 10 $P no_echo_pairs.py --D=inf --j=1 --K=60 --edge=-70 > ~/outwinding/edge_inf_1_60.log 2>&1
