#!/bin/bash
# accept.sh D THREADS: second grid, half period moved by +-0.1 %, cfl 2.5, constraint and the pole at the center
. /Users/nathan/Source/out-flow6/lib.sh; cd $O
D=$1; TH=${2:-3}; T="tol=1e-13"; T2="tol=1e-13"; PY=/Users/nathan/Source/venv-1326k/bin/python
W=/Users/nathan/Worktrees/choptuik-large-d/flow6
cp walk/s6_$D.log logs/s6_${D}_G1_walk.log; cp walk/s6_$D.txt sol/s6_$D.txt
dh=$(awk 'NR==3{printf "%.6f", 0.001*$1}' sol/s6_$D.txt)
# T2: round-off floor of Newton's steps on the second grid is 1e-14 to 4e-14
one() { t=$1; shift; grep -q "^SOLVED" logs/$t.log 2>/dev/null && return; run $TH solve "$@" > logs/$t.log 2>&1; echo "$(date -u +%H:%M) $t $(tail -1 logs/$t.log)"; }
one s6_${D}_G2 sol/s6_$D.txt sol/s6_${D}_G2.txt it=8 $G2 $T2
one s6_${D}_G1_hup sol/s6_$D.txt sol/x_${D}_up.txt it=30 dh=$dh $T
one s6_${D}_G1_hdn sol/s6_$D.txt sol/x_${D}_dn.txt it=30 dh=-$dh $T
# cfl 2.5 starts from the first grid: from the second grid's solution it sits at the floor and takes no full step
one s6_${D}_G2_cfl25 sol/s6_$D.txt sol/x_${D}_cfl.txt it=8 $G2 cfl=2.5 $T2
echo "constraint $(run $TH constraint sol/s6_${D}_G2.txt | tail -1)"
RAYON_NUM_THREADS=1 $PY $W/solver/newmath/flow_period.py center sol/s6_${D}_G2.txt --bin=$P
echo "ACCEPT RUNS DONE $D"
