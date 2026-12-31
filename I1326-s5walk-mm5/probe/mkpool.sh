#!/bin/bash
# mkpool.sh: probe/poolf, the pool and D 5.75 with every state filtered
O=/Users/nathan/Source/out-s5walk
mkdir -p $O/probe/poolf $O/probe/poolf_tmp
for f in $O/pool/*.rts $O/down2/5.75.rts; do
  b=${f##*/}
  bash $O/filter.sh "$f" "$O/probe/poolf_tmp/$b" || exit 1
  cp "$O/probe/poolf_tmp/$b" "$O/probe/poolf/$b"
done
ls $O/probe/poolf
