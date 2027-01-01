#!/bin/bash
# usage: g2.sh TAG THREADS D GRID DH  ; regrid the G1 solution at D onto GRID (G2|G3) and solve, with the half period shifted by DH
O=/home/nathan/Source/out-six_low
P=/home/nathan/Worktrees/choptuik-large-d/six_low/solver/newmath/flow_period/target/release/flow_period
export OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=$2
tag=$1; d=$3; g=$4; dh=$5
case $g in G1) spec="";; G2) spec="n0=26 nn=30 nf=22 k=60";; G3) spec="n0=28 nn=36 nf=26 k=64 pieces=24";; esac
nice -n 10 $P solve $O/${SRC:-r8}/s6_${d}_G1.txt $O/${OUT:-r9}/s6_${d}_${g}${tag}.txt $spec dh=$dh tol=${TOL:-1e-15} it=30 > $O/${OUT:-r9}/s6_${d}_${g}${tag}.log 2>&1
echo "$d $g$tag rc=$? $(tail -n1 $O/${OUT:-r9}/s6_${d}_${g}${tag}.log | cut -c1-110)"
