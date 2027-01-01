#!/bin/bash
# usage: scan.sh TAG COEFS...   each COEF is x1,b,m1,m2
cd /home/nathan/Source/out-cascade_dd
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
T=$PWD/target/release/flow_cascade
tag=$1; shift
printf '%s\n' "$@" | xargs -P 5 -I{} bash -c 'c={}; nice -n 10 '$T' run pol/s2.txt vec=r5/s2_f_sh_m1_m2.vec coef=$c smax=40 out=r5/'$tag'_$c 2>/dev/null | grep ^END | sed "s|^|$c |"' > r5/$tag.out
