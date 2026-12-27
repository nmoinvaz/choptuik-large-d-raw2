#!/bin/bash
# the recipe's walk for solution 6, from the recipe's own clone and environment
cd ~/Source/out-1326math/recipe; mkdir -p st; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; CHAIN="timeout 7200 nice -n 10 venv/bin/python lowd/solver/inner_conv/log_chain.py"
{
wait-arriba log --pattern '^D 11 from' --existing --timeout 40m ../logs/b50.log > /dev/null
cp ../st/r6_D10_*.npz ../st/f6_D12_*.npz ../st/f6_D13_*.npz ../st/f6_D14_*.npz ../st/f6_D11_M73_*.npz st/; rm -f st/seed; for f in st/f6_*; do mv "$f" "${f/f6/r6}"; done; ls st
date -u +%H:%M:%S
$CHAIN walk st/r6 9.5,9.05,8.65 $(ls st/r6_D1[01234]_*.npz | paste -sd,) --fine --it=20 --harm=15 --fill=1.4 --show; echo "walk: exit $?"
date -u +%H:%M:%S
} > ../logs/b53.log 2>&1
