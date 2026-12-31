#!/bin/bash
# resids.sh STATE...: max|F| and the constraint of each state
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=12
for f in "$@"; do
  echo "${f#/Users/nathan/Source/out-s5walk/}"
  nice -n 10 gtimeout 600 /Users/nathan/Source/out-s5walk/bin/rtl10 resid "$f" --kc=256 --ks=320 | grep -v "^ *$" | grep "max|F|\|onstraint"
done
