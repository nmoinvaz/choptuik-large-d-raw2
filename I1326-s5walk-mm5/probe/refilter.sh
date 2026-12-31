#!/bin/bash
# refilter.sh: the walked states from D 5.6 down, cut at harmonic 48, into poolf/
O=/Users/nathan/Source/out-s5walk
for f in down3/5.6 down3/5.525 down4/5.45 down4/5.375; do
  b=${f##*/}.rts
  bash $O/filter.sh "$O/$f.rts" "$O/probe/poolf_tmp/$b" 96 || exit 1
  cp "$O/probe/poolf_tmp/$b" "$O/poolf/$b"
done
ls $O/poolf
