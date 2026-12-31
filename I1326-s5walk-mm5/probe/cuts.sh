#!/bin/bash
# cuts.sh D M...: for each M, a pool with the walked states cut at harmonic M/2 (probe/cutM) and the start residuals at D by order
O=/Users/nathan/Source/out-s5walk
D=$1
shift
for M in "$@"; do
  p=$O/probe/cut$M
  mkdir -p $p $O/probe/cut${M}_tmp
  cp $O/poolf/*.rts $p/
  for f in down3/5.6 down3/5.525 down4/5.45 down4/5.375 down4/5.325 down4/5.275 down4/5.225; do
    b=${f##*/}.rts
    bash $O/filter.sh "$O/$f.rts" "$O/probe/cut${M}_tmp/$b" $M || exit 1
    cp "$O/probe/cut${M}_tmp/$b" "$p/$b"
  done
  echo "== M $M"
  env RAYON_NUM_THREADS=8 /Users/nathan/Source/venv-1336dd/bin/python $O/next.py $D $p $O/probe/w_cut$M.rts --orders=3:8 --top=1e9
done
