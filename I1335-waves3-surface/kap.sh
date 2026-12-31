#!/bin/sh
O=C:/Users/nathan/Source/out-waves3; S=$1; l=$2; name=$3; shift 3
for k in "$@"; do sh $O/job.sh ${name}_k$k spectrum $S $l --out=$O/s1/spectrum_$name.csv --degrees=128 --kappa=$k; done
