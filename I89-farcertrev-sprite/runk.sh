#!/bin/zsh
cd ~/wfarcertrev/solver/inner_conv
O=~/outfarcertrev/runs
for J in 45 70 90; do
  nice -n 10 ~/venv/bin/python far_weighted_cert.py k --J0=$J --ellmax=$((28*J)) --out=$O/K$J.json > $O/K$J.log 2>&1; echo "k$J exit $?" >> $O/exits.txt
done
echo kdone >> $O/exits.txt
