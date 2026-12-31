#!/bin/bash
# chain.sh NAME START.rts THREADS: solve START to noise 1e-19 in NAME/a, then from there to 1e-26 with exact factors in NAME/
cd /home/nathan/Source/out-s6low/r2 || exit 2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=$3
X=/home/nathan/Worktrees/choptuik-large-d/s6low/solver/rt/shoot/target/release/rtshoot
mkdir -p $1/a || exit 2
common="--kc=192 --ks=320 --weak=224 --tau_c=1e-9 --full=1 --fast=1"
a="$common --iter=12 --noise=1e-12,1e-16,1e-19 --curve=1e-8 --pass=3e-5 --tol=3e-5"
echo "$X newton $2 $1/a/out.rts $a" > $1/a/cmd
/usr/bin/time -v nice -n 10 $X newton $2 $1/a/out.rts $a > $1/a/log 2>&1
echo "$1 stage a: exit $? $(date -u '+%H:%M')" | tee -a $1/done
b="$common --iter=10 --noise=1e-19,1e-22,1e-24,1e-26 --curve=1e-14 --pass=1e-9 --tol=1e-9"
echo "$X newton $1/a/out.rts $1/out.rts $b" > $1/cmd
/usr/bin/time -v nice -n 10 $X newton $1/a/out.rts $1/out.rts $b > $1/log 2>&1
echo "$1 stage b: exit $? $(date -u '+%H:%M')" | tee -a $1/done
