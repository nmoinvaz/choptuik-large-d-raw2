#!/bin/bash
# stagea.sh NAME START.rts THREADS: solve START to noise 1e-19 (tol 3e-5), the end for every point of the walk
cd /home/nathan/Source/out-s6low/r4 || exit 2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=$3
X=/home/nathan/Worktrees/choptuik-large-d/s6low/solver/rt/shoot/target/release/rtshoot
mkdir -p $1 || exit 2
a="--kc=192 --ks=320 --weak=224 --tau_c=1e-9 --full=1 --fast=1 --iter=12 --noise=1e-12,1e-16,1e-19 --curve=1e-8 --pass=3e-5 --tol=3e-5"
echo "$X newton $2 $1/out.rts $a" > $1/cmd
/usr/bin/time -v nice -n 10 $X newton $2 $1/out.rts $a > $1/log 2>&1
echo "$1: exit $? $(date -u '+%H:%M')" | tee -a $1/done
