#!/bin/bash
# accept.sh SOL D   the solves the acceptance rule of flow_period.py table asks for, from the G1 walk solution sol/w<SOL>_<D>_G1.txt:
# G1 with h moved up and down by 0.005 (hup, hdn), G2 (second grid), G2 at cfl 2.5; logs/s<SOL>_<D>_<GRID>_<START>.log
# accept.sh SOL D PART   runs one of hup hdn g2 cfl25 (cfl25 needs g2's solution), so the independent ones can run side by side
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=${RAYON_NUM_THREADS:-1}
P=/home/nathan/Worktrees/choptuik-large-d/five_low/solver/newmath/flow_period/target/release/flow_period
cd /home/nathan/Source/out-five_low
sol=$1; d=$2; part=${3:-all}
g1="n0=20 nn=24 nf=18 k=50"; g2="n0=26 nn=30 nf=22 k=60"
w=sol/w${sol}_${d}_G1.txt
run() { log=$1; shift; $P solve "$@" > $log 2>&1; echo "$sol $d $(basename $log .log) rc=$? $(tail -n 1 $log | cut -c1-110)"; }
[ $part = all -o $part = hup ] && run logs/s${sol}_${d}_G1_hup.log $w sol/w${sol}_${d}_G1_hup.txt dh=0.005 $g1
[ $part = all -o $part = hdn ] && run logs/s${sol}_${d}_G1_hdn.log $w sol/w${sol}_${d}_G1_hdn.txt dh=-0.005 $g1
[ $part = all -o $part = g2 ] && run logs/s${sol}_${d}_G2.log $w sol/w${sol}_${d}_G2.txt $g2
[ $part = all -o $part = cfl25 ] && run logs/s${sol}_${d}_G2_cfl25.log sol/w${sol}_${d}_G2.txt sol/w${sol}_${d}_G2_cfl25.txt cfl=2.5 $g2
exit 0
