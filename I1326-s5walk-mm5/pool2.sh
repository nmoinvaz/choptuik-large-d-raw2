#!/bin/bash
# pool2.sh: poolc2/, the walk's start pool: each solved state cut at 2 times the line of its harmonics 4..14 (clean.py)
set -eu
O=/Users/nathan/Source/out-s5walk
py=/Users/nathan/Source/venv-1336dd/bin/python
mkdir -p $O/poolc2
for s in pool/6.7947 pool/6.7 pool/6.6 pool/6.5 pool/6.35 pool/6.25 pool/6.125 pool/6 down2/5.875 down2/5.75 down3/5.6 \
    down3/5.525 exact2/5.45 down6/5.4 t535d/5.35; do
  echo "$s $($py $O/clean.py $O/$s.rts $O/poolc2/${s##*/}.rts --fit=4:14 --leave=2)"
done
