#!/bin/bash
# solve.sh D THREADS: the start_D.rts of this folder on 96 points, fast settings
cd /home/nathan/Source/out-s6low/m1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=$2
X=/home/nathan/Worktrees/choptuik-large-d/s6low/solver/rt/shoot/target/release/rtshoot
/usr/bin/time -v nice -n 10 $X newton start_$1.rts solved_$1.rts --kc=192 --ks=240 --weak=224 --fast=1 --iter=10 \
  --noise=1e-12,1e-16,1e-19 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --full=1 > solve_$1.log 2>&1
echo "exit $?" >> solve_$1.log
