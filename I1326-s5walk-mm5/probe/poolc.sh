#!/bin/bash
# poolc.sh: every state down to D 5.45 cleaned (clean.py, fit 8:18) into poolc/
O=/Users/nathan/Source/out-s5walk
py=/Users/nathan/Source/venv-1336dd/bin/python
mkdir -p $O/poolc
for f in pool/6 pool/6.125 pool/6.25 pool/6.35 pool/6.5 pool/6.6 pool/6.7 pool/6.7947 down2/5.875 down2/5.75 down3/5.6 down3/5.525 down4/5.45; do
  b=${f##*/}
  m=$($py $O/clean.py $O/$f.rts $O/poolc/$b.rts --fit=8:18) || exit 1
  echo "$b $m"
done
