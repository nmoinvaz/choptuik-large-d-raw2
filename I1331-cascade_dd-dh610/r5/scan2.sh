#!/bin/bash
cd /home/nathan/Source/out-cascade_dd
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
T=$PWD/target/release/flow_cascade
tag=$1; ref=$2; shift; shift
printf '%s\n' "$@" | xargs -P 5 -I{} bash -c 'c={}; nice -n 10 '$T' run pol/s2.txt vec=r5/bs2a.vec coef=$c,0,0,0 smax=40 refine='$ref' out=r5/'$tag'_$c 2>/dev/null | grep ^END | sed "s|^|$c |"' > r5/$tag.out
