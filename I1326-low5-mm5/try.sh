#!/bin/sh
# try.sh D BY N: predict D from the N nearest listed states by BY and print the start's residual
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
from=$( { cat walk/M128/list; echo "6.7 walk/M128/from96/6.7.rts"; echo "6.7947 walk/M128/from96/6.7947.rts"; } | awk -v D="$1" '$1 > D' | sort -g -k1,1 | head -"$3" | cut -d' ' -f2 | tr '\n' ' ')
o="pred/$1_$(echo "$2" | tr '/^' '__')_$3"
nice -n 10 ./rtl10 predict "$o.rts" $from --to="$1" --by="$2" > "$o.log" 2>&1 || exit 1
nice -n 10 ./rtl10 resid "$o.rts" --kc=256 --ks=320 > "$o.resid" 2>&1
echo "D $1 by $2 n $3: $(grep -E 'max\|F\||constraint' "$o.resid" | sed -E 's/  phase [^;]*; //; s/, top quarter.*//' | tr '\n' ' ')"
