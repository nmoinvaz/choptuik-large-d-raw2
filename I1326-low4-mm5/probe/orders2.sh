#!/bin/sh
# orders.sh D ORDER...: predict to D from the ORDER nearest walk states (5 up), then the start's residual
cd /Users/nathan/Source/out-low4 || exit 2
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
D=$1
shift
for n in "$@"; do
  set --
  for d in $(printf '%s\n' 5 5.08 5.18 5.28 5.3 5.39 5.5 6 | head -$n); do set -- "$@" s4walk/M96/$d.rts; done
  ./rtl10 predict probe/p${BY%%/*}${D}_o$n.rts "$@" --to=$D --by=${BY} > /dev/null || exit 1
  echo "D $D order $n"
  nice -n 10 ./rtl10 resid probe/p${BY%%/*}${D}_o$n.rts --kc=192 --ks=240 > probe/r${BY%%/*}$D.$n.txt; grep -E "max|F||Delta|constraint" probe/r${BY%%/*}$D.$n.txt | head -4
done
